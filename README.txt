Custom LM Studio runtimes, Windows x64

Models are not included. Install Python 3.14 x64, LM Studio with CUDA 12 llama.cpp 2.86.1 and CUDA 13 vendor runtime; restart LM Studio after installation. Extract this archive and run: py -3.14 install.py

Provide existing GGUF paths for Bonsai, LingLoop, and Qwen4. The installer copies engines, Python dependencies, and PolyStrata terminal into a new directory, then creates four runtime entries. Select the automatic runtime in LM Studio. Tested only on the originating Windows PC; installer has not been tested on another PC. LingLoop is CPU-only. Qwen4 has a RAM guard configured for 32 GB; review qwen4-memory-guard.json and polystrata-base.json before use. Qwen4 requires CUDA 13 runtime DLLs from LM Studio even if CUDA 12 is already present. Existing GGUF models are not modified. Runtime packages are based on LM Studio 2.86.1 and compatibility with other versions is not assured.
