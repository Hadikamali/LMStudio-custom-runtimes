using System;
using System.IO;
using System.IO.Compression;
using System.Diagnostics;
using System.Drawing;
using System.Threading.Tasks;
using System.Windows.Forms;
class Setup : Form {
 TextBox lm=new TextBox(), model=new TextBox(), dest=new TextBox(), status=new TextBox(); Button install=new Button(); bool busy;
 static string Q(string s){return "\""+s.Replace("\"", "")+"\"";}
 void LabelAt(string text,int y){Controls.Add(new Label{Text=text,Left=20,Top=y,Width=710,Height=38});}
 Button ButtonAt(string text,int x,int y,EventHandler action){var b=new Button{Text=text,Left=x,Top=y,Width=155,Height=32}; b.Click+=action;Controls.Add(b);return b;}
 public Setup(){Text="PolyStrata for LM Studio | Windows x64";ClientSize=new Size(760,590);Font=new Font("Segoe UI",10);FormBorderStyle=FormBorderStyle.FixedDialog;MaximizeBox=false;
 LabelAt("Install the bundled custom Qwen4 PolyStrata runtime. Python is included.\nRequires NVIDIA CUDA 13 drivers, AVX2, and your existing Qwen4 GGUF.",18);
 ButtonAt("Get LM Studio",20,68,(s,e)=>Process.Start("https://lmstudio.ai/download"));
 ButtonAt("Download runtimes",185,68,(s,e)=>GetRuntimes());
 ButtonAt("Official PolyStrata",350,68,(s,e)=>Process.Start("https://github.com/simplexai-labs/PolyStrata"));
 LabelAt("LM Studio data folder (normally your user profile's .lmstudio folder)",114);lm.SetBounds(20,142,550,28);lm.Text=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.UserProfile),".lmstudio");Controls.Add(lm);ButtonAt("Browse...",580,140,(s,e)=>Folder(lm));
 LabelAt("Qwen4 GGUF model file (model weights are not bundled)",184);model.SetBounds(20,211,550,28);Controls.Add(model);ButtonAt("Choose GGUF...",580,208,(s,e)=>{using(var d=new OpenFileDialog{Filter="GGUF model|*.gguf"})if(d.ShowDialog()==DialogResult.OK)model.Text=d.FileName;});
 LabelAt("Install folder (choose a new folder; allow at least 2 GB free)",253);dest.SetBounds(20,280,715,28);dest.Text=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"PolyStrata-LMStudio");Controls.Add(dest);
 install=ButtonAt("Install PolyStrata",20,325,async(s,e)=>await Install());
 status.SetBounds(20,373,715,195);status.Multiline=true;status.ReadOnly=true;status.ScrollBars=ScrollBars.Vertical;status.Text="1. Install and open LM Studio on the destination PC.\r\n2. Download its required CUDA runtimes using the button above.\r\n3. Close LM Studio, select your Qwen4 GGUF, then install.\r\n\r\nCustom integration pinned to llama.cpp 2.86.1. No administrator access needed.\r\nExisting memory guard: 12 GiB free before load, 18 GiB process limit.\r\nThis installer does not download model weights or change your default engine.";Controls.Add(status);
 FormClosing+=(s,e)=>{if(busy)e.Cancel=true;}; }
 void Folder(TextBox t){using(var d=new FolderBrowserDialog{SelectedPath=t.Text})if(d.ShowDialog()==DialogResult.OK)t.Text=d.SelectedPath;}
 void GetRuntimes(){string bin=Path.Combine(lm.Text,"bin","lms.exe");if(!File.Exists(bin)){MessageBox.Show("Install and open LM Studio first. If needed, enable its lms CLI. Then retry.\nOfficial download: lmstudio.ai/download");return;}
 Process.Start(new ProcessStartInfo("cmd.exe","/k "+"\""+Q(bin)+" runtime get llama.cpp-win-x86_64-nvidia-cuda12-avx2@2.86.1 && "+Q(bin)+" runtime get llama.cpp:cuda13\""){UseShellExecute=true});}
 async Task Install(){if(busy)return;string path=Path.GetFullPath(dest.Text.Trim()), data=Path.GetFullPath(lm.Text.Trim()), gguf=model.Text.Trim();
 if(!Environment.Is64BitOperatingSystem || !File.Exists(gguf)){MessageBox.Show("Select an existing Qwen4 GGUF on Windows x64.");return;}
 if(Directory.Exists(path)){MessageBox.Show("Choose a new installation folder. If a previous attempt failed, select a different folder.");return;}
 if(Process.GetProcessesByName("LM Studio").Length>0){MessageBox.Show("Close LM Studio before installing.");return;}
 if(!Directory.Exists(Path.Combine(data,"extensions","backends","llama.cpp-win-x86_64-nvidia-cuda12-avx2-2.86.1")) || !Directory.Exists(Path.Combine(data,"extensions","backends","vendor","win-llama-cuda13-vendor-v1"))){MessageBox.Show("Required runtimes missing. Use Download runtimes first (CUDA 12 version 2.86.1 and CUDA 13).");return;}
 busy=true;install.Enabled=false;status.Text="Extracting bundled engine and Python. Please wait...";
 try{string result=await Task.Run(()=>{Directory.CreateDirectory(path);using(var stream=typeof(Setup).Assembly.GetManifestResourceStream("payload"))using(var zip=new ZipArchive(stream,ZipArchiveMode.Read)){foreach(var entry in zip.Entries){string file=Path.GetFullPath(Path.Combine(path,entry.FullName));if(!file.StartsWith(path+Path.DirectorySeparatorChar,StringComparison.OrdinalIgnoreCase))throw new Exception("Invalid archive path");Directory.CreateDirectory(Path.GetDirectoryName(file));if(entry.Name!="")entry.ExtractToFile(file);}}
 var p=new Process{StartInfo=new ProcessStartInfo(Path.Combine(path,"python","python.exe"),Q(Path.Combine(path,"setup.py"))+" "+Q(path)+" "+Q(data)+" "+Q(gguf)){UseShellExecute=false,CreateNoWindow=true,RedirectStandardOutput=true,RedirectStandardError=true}};p.Start();var err=p.StandardError.ReadToEndAsync();string output=p.StandardOutput.ReadToEnd();p.WaitForExit();string errors=err.Result;if(p.ExitCode!=0)throw new Exception(output+errors+"\r\nExtracted files remain at "+path);return output;});status.Text=result;}
 catch(Exception e){status.Text="Installation failed: "+e.Message;}finally{busy=false;install.Enabled=true;}}
 [STAThread]static void Main(string[] args){Application.EnableVisualStyles();if(args.Length==1 && args[0]=="--check-payload"){using(var s=typeof(Setup).Assembly.GetManifestResourceStream("payload"))using(var z=new ZipArchive(s,ZipArchiveMode.Read)){foreach(var e in z.Entries)using(var f=e.Open())f.CopyTo(Stream.Null);}return;}Application.Run(new Setup());}
}

