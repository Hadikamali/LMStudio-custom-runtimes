# LingLoop CPU server

## What is this component?

This is the supplied standalone LingLoop server. The bundle configures this route for CPU execution.

## How it fits into the project

The original install.py records the selected LingLoop GGUF and this directory’s llama-server.exe in engines.json. The router selects it explicitly in lingloop mode or by model-path matching in auto mode. Before launch, it reads the server’s --help output and removes unsupported LM Studio arguments.

## What the download includes

The native llama-server.exe. Model weights are separate and are not included in the release.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `lingloop/`. [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## How to use it

Use the original multi-runtime installation workflow for this route. The current graphical installer registers PolyStrata only; it does not install LingLoop automatically.

[Project overview](../README.md) · [Installation guide](../docs/INSTALL.md)
