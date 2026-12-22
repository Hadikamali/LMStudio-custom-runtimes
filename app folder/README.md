# Ready-to-run Windows installer

## What is this component?

This is the starting point for users installing the custom PolyStrata integration. The GUI handles configuration without requiring users to compile C# or manually rewrite JSON paths.

## How it fits into the project

The wizard collects the LM Studio data directory and GGUF path, checks required runtimes, extracts its engine and private Python payload, and registers a separate PolyStrata backend. The original install.py provides the broader multi-runtime workflow.

## What the download includes

PolyStrata-LMStudio-Setup.exe, Installer-source.zip and SHA256.txt. The source ZIP is for inspection; it is not required beside the standalone EXE.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `app folder/`. [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## How to use it

Extract the complete project ZIP and run the EXE here. LM Studio, CUDA 12 runtime 2.86.1, CUDA 13 vendor libraries and a compatible GGUF remain prerequisites. Actual model loading and GPU inference have not been tested in this environment.

[Project overview](../README.md) · [Installation guide](../docs/INSTALL.md)
