# polystrata runtime registration template

## Role in this project

This template registers the polystrata runtime mode with LM Studio. The router starts the Python server and PolyStrata engine using a configuration generated for the selected model. backend-manifest.json declares compatibility, display-data.json supplies the visible name, and engine-protocol.json identifies the launcher.

## What you get from the release

The release supplies the three metadata files. During installation, a stock backend is copied and special-runtime.exe plus launcher.json are added. The current graphical installer registers only the polystrata template.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `templates/llama.cpp-win-x86_64-special-polystrata-avx2-2.86.1/`. Preserve the directory structure so relative source and data paths remain valid.

[Parent component guide](../README.md) · [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full)
