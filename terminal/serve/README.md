# HTTP API and engine adapters

## Role in this project

serve.server accepts HTTP requests, loads model configuration and forwards generation to the configured backend. This adapter launches it with --engine strata. router.py then adapts /props and /health for LM Studio.

## What you get from the release

The release supplies server.py, supporting service and adapter modules, chat templates and companion files. This layer also needs the native engine and matching Python dependencies.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `terminal/serve/`. Preserve the directory structure so relative source and data paths remain valid.

[Parent component guide](../README.md) · [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full)
