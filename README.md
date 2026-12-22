# LM Studio Custom Runtimes

**Windows x64 · Custom runtime adapters · Standalone PolyStrata setup**

A collection of supplied inference engines, LM Studio runtime templates and a Windows installer for the custom **PolyStrata / Qwen4** integration.

[**Download complete project**](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) · [**Release notes**](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full) · [**Installation guide**](docs/INSTALL.md) · [فارسی](README.fa.md)

> **Looking for the EXE?** Download the complete ZIP, extract it, and open `app folder/PolyStrata-LMStudio-Setup.exe`.

## Start here

1. Download the [complete release ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) — **793.6 MiB**.
2. Install and open [LM Studio](https://lmstudio.ai/download) on the destination PC.
3. Run the installer from `app folder/`, prepare the required CUDA runtimes, and select your compatible Qwen4 GGUF.
4. Restart LM Studio and choose the custom PolyStrata runtime for that model.

The installer includes its own Python environment. Model weights are **not included**. Read [setup requirements and removal instructions](docs/INSTALL.md) before installation.

## Repository map

| Folder | What you will find |
| --- | --- |
| [app folder](app%20folder/README.md) | The standalone Windows setup application and its supporting distribution files. |
| [installer-source](installer-source/README.md) | Source for the Windows setup wizard and the scripts that stage and package its payload. |
| [lingloop](lingloop/README.md) | The supplied CPU-only LingLoop engine, selected through the custom router. |
| [prism](prism/README.md) | The supplied llama. |
| [polystrata](polystrata/README.md) | Native PolyStrata binaries and the model-specific Qwen4 expert profile used by this adapter. |
| [qwen4-pack](qwen4-pack/README.md) | Tokenizer data and chat formatting used by the Qwen4 configuration. |
| [site-packages](site-packages/README.md) | The supplied third-party Python packages, including CPython 3. |
| [full-project](full-project/README.md) | The full native bundle is distributed as a Release asset rather than split ZIP files in Git history. |
| [templates](templates/README.md) | Manifest and display metadata for the custom automatic, Bonsai, LingLoop and PolyStrata runtime entries. |
| [terminal](terminal/README.md) | The supplied Python server layer used by the custom adapter, together with upstream CLI, integration, benchmark and development utilities. |
| [docs](docs/README.md) | Setup instructions and download guidance for this custom runtime bundle. |

## Sources here, complete binaries in Releases

The repository contains editable sources, configuration, templates and documentation. Large native engines, bundled dependencies and installer archives are available in the [complete Release](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full). Every main folder has its own contents guide and download reference.

**Use the named complete ZIP asset.** GitHub's automatically generated source ZIP is not the complete runnable bundle. See [downloads and SHA-256 verification](docs/DOWNLOADS.md). No Git LFS or split ZIP assembly is required.

## Compatibility and validation

- Custom integration based on LM Studio CUDA 12 llama.cpp **2.86.1**, with CUDA 13 vendor libraries for PolyStrata.
- Windows x64, AVX2 CPU and compatible NVIDIA GPU; RAM/VRAM requirements depend on the model.
- The supplied Qwen4 profile and memory guard are preserved. Other models and hardware need separate validation.
- Installer packaging, Python imports and simulated registration were checked. **Actual model loading and GPU inference were not tested here.** The EXE is unsigned.

## Project references

- [PolyStrata upstream](https://github.com/simplexai-labs/PolyStrata) — engine and server project.
- [LM Studio runtime CLI](https://lmstudio.ai/docs/cli/runtime/runtime) — official runtime management.
- [Installer build notes](installer-source/BUILD-NOTES.md) — source packaging workflow and original path assumptions.

This is a custom integration bundle. Keep the supplied third-party license notices when redistributing its components.
