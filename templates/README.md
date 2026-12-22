# LM Studio runtime registration templates

## What is this component?

This directory describes how custom runtimes appear to LM Studio and which launcher it should execute. It contains metadata rather than inference engines.

## How it fits into the project

Installation copies an existing CUDA 12 backend, overlays the selected template and adds special-runtime.exe plus launcher.json. Launcher.cs reads that configuration and invokes router.py in auto, bonsai, lingloop or polystrata mode.

## What the download includes

Four template directories, each containing backend-manifest.json, display-data.json and engine-protocol.json. Executables and the final launcher configuration are supplied during installation.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `templates/`. [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## How to use it

Use an installer to register a backend. A template directory alone is not runnable, and changing its display name does not change the underlying engine. The current GUI registers only the PolyStrata template.

[Project overview](../README.md) · [Installation guide](../docs/INSTALL.md)
