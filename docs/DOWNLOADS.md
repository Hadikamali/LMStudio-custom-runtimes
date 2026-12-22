# Download the complete project

[**Complete ZIP — 793.6 MiB**](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) · [Release notes](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full)

Choose `LMStudio-custom-runtimes-complete.zip` from the Release assets. It contains the supplied runtime engines, Python dependencies, installer, source and documents. GitHub's automatic source archives contain tracked repository files only.

1. Download and extract the complete ZIP.
2. Open `app folder/PolyStrata-LMStudio-Setup.exe` for the Windows setup wizard.
3. Follow the [installation guide](INSTALL.md). Model weights and LM Studio are separate prerequisites.

## Verify the ZIP

```powershell
Get-FileHash .\LMStudio-custom-runtimes-complete.zip -Algorithm SHA256
```

Expected SHA-256:

```text
af40e29a6399d138db304b1337df6cb80d55740d1a8cbbfc320588ee1f7acbda
```

The release ZIP is the original packaged snapshot. Documentation in the repository may be newer; editing a README does not modify the published binary bundle. No LFS is required.
