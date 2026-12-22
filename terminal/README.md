# Python API server and model management

## What is this component?

This directory connects text requests, tokenizer processing and the native inference engine. Despite its name, it contains the API service and management code as well as terminal tools.

## How it fits into the project

router.py starts python -m serve.server --engine strata using a generated run configuration. The server talks to the native engine; the router adapts /health and /props responses to LM Studio’s expectations over loopback.

## What the download includes

serve/ for the API, strata_control/ for lifecycle and configuration logic, strata_cli/ and polystrata.py for command-line use, plus bench/, data/, tools/ and integrations/. Binary supporting data is included in the complete ZIP.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `terminal/`. [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## How to use it

Keep this directory with the engine and matching site-packages. Direct use of polystrata.py requires an installed model’s configuration and prepared Python environment; copying the server sources does not install a model.

[Project overview](../README.md) · [Installation guide](../docs/INSTALL.md)
