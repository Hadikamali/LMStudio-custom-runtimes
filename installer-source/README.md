# Installer source

Source for the Windows setup wizard and the scripts that stage and package its payload.

## Contents

| File or directory | Purpose |
| --- | --- |
| `Setup.cs` | Windows Forms interface and payload extraction. |
| `setup.py` | Dependency checks, configuration and runtime registration. |
| `build.py / embed.py / pack.py` | Payload staging, private Python setup and archive packaging. |
| `BUILD-NOTES.md` | Build commands and required inputs; original paths may need adjustment. |

## Get the complete files

[Download complete project ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) · [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full)

Extract the ZIP and open `installer-source/` to obtain the matching files. The Git repository keeps editable sources and documentation; bundled binaries, dependencies and distribution archives are supplied through Releases. GitHub’s automatic **Source code (zip)** is not the complete runtime bundle.

[Project overview](../README.md) · [Installation](../docs/INSTALL.md)
