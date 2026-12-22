# Prism engine for the Bonsai route

## What is this component?

This is a supplied llama.cpp-derived native engine bundle. In this project, the Bonsai route uses its server.

## How it fits into the project

install.py maps the bonsai engine to prism/llama-server.exe. The router adds the engine directory and LM Studio CUDA 12 vendor libraries to the child process PATH, filters unsupported flags against the server’s --help output, and launches it.

## What the download includes

llama-server.exe, engine libraries including ggml-cuda.dll and llama.dll, and companion tools such as llama-cli.exe and llama-quantize.exe. The router does not invoke every bundled utility.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `prism/`. [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## How to use it

Keep the server and its DLLs together. Replacing only one executable can mix incompatible engine-library versions. Use the original installer’s Bonsai configuration; the PolyStrata GUI does not configure this route.

[Project overview](../README.md) · [Installation guide](../docs/INSTALL.md)
