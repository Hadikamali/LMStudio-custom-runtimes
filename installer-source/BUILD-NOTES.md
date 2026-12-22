# Build notes

Setup.cs is the Windows Forms installer (compile with .NET Framework csc.exe, x64 winexe).
setup.py performs runtime validation, configuration and staged registration.
build.py stages selected files from the original directory (adjust root).
embed.py extracts the official Python embeddable ZIP into the stage directory and configures its explicit import paths.
pack.py packages the stage tree into payload.zip.

Place Python 3.14.11 x64 embeddable ZIP at work/python.zip; obtain it from the official URL in README.md. Run build.py, embed.py and pack.py with Python 3.12+. The final command from the workspace root is:

C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe /nologo /target:winexe /platform:x64 /out:outputs\PolyStrata-LMStudio-Setup.exe /r:System.Windows.Forms.dll /r:System.Drawing.dll /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll /resource:work\payload.zip,payload work\Setup.cs

Run the EXE with --check-payload to read all embedded ZIP entries without installing anything. The native engines and Python dependencies come from the user-supplied directory; this source archive does not duplicate those large assets.
