# PolyStrata native inference engine

## What is this component?

This directory contains the native programs that perform model inference. The Python server in terminal supplies the API and process-management layer around this engine.

## How it fits into the project

When router.py selects the polystrata route, it builds a run configuration from polystrata-base.json and starts terminal/serve.server. That configuration identifies strata-poly.exe, the tokenizer, the expert profile and the CUDA 13 library directory. Installation rewrites these paths for the destination PC.

## What the download includes

strata-poly.exe, strata-vision.exe, BUILD.json and profiles/qwen4exp-40x256.prof. The supplied vision executable does not mean vision is enabled: the current router advertises text-only modalities.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `polystrata/`. [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## How to use it

Use the installer to configure the engine. Copying the EXE alone omits the server, tokenizer and CUDA dependencies needed by this integration.

[Project overview](../README.md) · [Installation guide](../docs/INSTALL.md)
