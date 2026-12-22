using System;
using System.IO;
using System.Diagnostics;
using System.Runtime.InteropServices;
using System.Web.Script.Serialization;
using System.Collections.Generic;
class Launcher {
    [DllImport("kernel32.dll", CharSet=CharSet.Unicode)] static extern IntPtr CreateJobObject(IntPtr a,string n);
    [DllImport("kernel32.dll")] static extern bool SetInformationJobObject(IntPtr h,int c,IntPtr p,uint l);
    [DllImport("kernel32.dll")] static extern bool AssignProcessToJobObject(IntPtr h,IntPtr p);
    [StructLayout(LayoutKind.Sequential)] struct Basic { public long a,b; public uint flags; public UIntPtr min,max; public uint count; public UIntPtr affinity; public uint priority,scheduling; }
    [StructLayout(LayoutKind.Sequential)] struct Io { public ulong a,b,c,d,e,f; }
    [StructLayout(LayoutKind.Sequential)] struct Limits { public Basic basic; public Io io; public UIntPtr process,job,peakProcess,peakJob; }
    static IntPtr job;
    static string Q(string s) { return "\"" + System.Text.RegularExpressions.Regex.Replace(s,"(\\\\*)\"", "$1$1\\\"").TrimEnd() + (s.EndsWith("\\") ? "\\" : "") + "\""; }
    static int Main(string[] args) {
        try {
            job=CreateJobObject(IntPtr.Zero,null); var limits=new Limits(); limits.basic.flags=0x2000;
            int len=Marshal.SizeOf(limits); IntPtr ptr=Marshal.AllocHGlobal(len); Marshal.StructureToPtr(limits,ptr,false);
            bool ok=SetInformationJobObject(job,9,ptr,(uint)len); Marshal.FreeHGlobal(ptr);
            if(!ok || !AssignProcessToJobObject(job,Process.GetCurrentProcess().Handle)) throw new Exception("Cannot establish engine process cleanup job");
            string here=Path.GetDirectoryName(System.Reflection.Assembly.GetExecutingAssembly().Location);
            var cfg=new JavaScriptSerializer().Deserialize<Dictionary<string,string>>(File.ReadAllText(Path.Combine(here,"launcher.json")));
            string cmd=Q(cfg["script"])+" "+Q(Path.Combine(here,"launcher.json"));
            foreach(string a in args) cmd+=" "+Q(a);
            var si=new ProcessStartInfo(cfg["python"],cmd); si.UseShellExecute=false; si.CreateNoWindow=true;
            si.RedirectStandardOutput=true; si.RedirectStandardError=true;
            var child=new Process();child.StartInfo=si;
            child.OutputDataReceived+=(s,e)=>{if(e.Data!=null)Console.Out.WriteLine(e.Data);};
            child.ErrorDataReceived+=(s,e)=>{if(e.Data!=null)Console.Error.WriteLine(e.Data);};
            child.Start();child.BeginOutputReadLine();child.BeginErrorReadLine();child.WaitForExit(); return child.ExitCode;
        } catch(Exception e) { Console.Error.WriteLine("Special runtime launcher: "+e.Message); return 1; }
    }
}
