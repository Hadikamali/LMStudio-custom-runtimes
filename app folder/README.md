# PolyStrata for LM Studio

Run PolyStrata-LMStudio-Setup.exe on the destination Windows x64 PC. The single EXE includes the supplied PolyStrata engine, Qwen4 tokenizer/profile, server, Python 3.14.11 and its dependencies. Keep only the EXE to transfer it; no adjacent files are required.

1. Use Get LM Studio to open the official download page, install it, and open it once. This installer does not silently install LM Studio.
2. Select the correct LM Studio data directory if it differs from %USERPROFILE%\.lmstudio. Use Download runtimes to fetch CUDA 12 llama.cpp version 2.86.1, then CUDA 13. Follow the official CLI prompts. If lms.exe is missing, enable/install LM Studio's CLI. Alternatively use Ctrl+Shift+R in LM Studio to manage runtimes.
3. Close LM Studio. Choose the existing compatible Qwen4 GGUF and a new installation folder. Click Install PolyStrata. Model weights are not included or downloaded.
4. Restart LM Studio. Choose PolyStrata - Qwen4 35B (CUDA 13) for that model in its runtime/load settings. Keep unrelated models on the stock runtime. The installer does not set a global default or automatically import model files into LM Studio. If necessary use LM Studio's model import/location settings to make the GGUF visible.

This packages the custom Qwen4 adapter from your supplied folder, including engine BUILD.json version 0.1.66; it is not the upstream universal PolyStrata installer. Other PolyStrata models, AMD and ARM64 are outside this adapter's scope. The upstream installer supports more configurations.

Requires an AVX2 x64 CPU, compatible NVIDIA GPU and CUDA 13 driver (upstream recommends NVIDIA driver 580+), and enough RAM/VRAM for your model. Allow at least 2 GB disk for extraction plus the installed LM Studio runtimes and model. The existing guard requires 12 GiB free RAM before loading, caps the engine process tree at 18 GiB RSS, and stops it below 4 GiB available system RAM. Edit qwen4-memory-guard.json in the installed folder if your hardware requires different limits. This installer preserves the supplied Qwen4 profile and tuning; it does not benchmark or optimize them for your GPU.

Installation creates a separate backend named llama.cpp-win-x86_64-special-polystrata-avx2-2.86.1 under the chosen data folder's extensions\backends. Existing stock runtimes are preserved. Duplicate installation is rejected. Failed extraction/setup leaves the selected installation folder for inspection; choose a fresh directory to retry. Runtime registration is staged and only moved into place after configuration and dependency checks pass.

To remove: close LM Studio and its model processes, delete ONLY the above custom backend folder, then delete the installation folder you selected. Your GGUF and stock runtimes remain. The installation folder contains installation.json with the exact runtime path. Do not delete your entire .lmstudio directory.

Validation: compiled x64 Windows GUI; bundled Python and native dependency imports; simulated runtime registration with spaced paths; stock-file preservation; rejection of missing dependencies, invalid GGUF and duplicate installation; full embedded archive read check. No actual LM Studio model loading or GPU inference was tested here. The EXE is unsigned.

Sources researched 2026-12-22:
- https://github.com/simplexai-labs/PolyStrata
- https://github.com/simplexai-labs/PolyStrata/blob/main/docs/INSTALL.md
- https://lmstudio.ai/docs/cli/runtime/runtime
- https://lmstudio.ai/download
- https://www.python.org/ftp/python/3.14.11/python-3.14.11-embed-amd64.zip

Bundled third-party license files are retained, including Python's license, Python dependency metadata, and PolyStrata's MIT license. The provided native custom adapter and model-specific assets are packaged as supplied. Installer source is provided separately for inspection.
