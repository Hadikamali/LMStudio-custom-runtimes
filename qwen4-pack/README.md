# Qwen4 tokenizer package

## What is this component?

This directory provides the tokenizer and chat formatting used to turn text messages into model input. It does not contain the model weights.

## How it fits into the project

The tokenizer field in polystrata-base.json points to qwen4-pack/tokenizer. The installer updates that path, allowing the Python server to locate the matching vocabulary, merges and chat template.

## What the download includes

tokenizer/tokenizer.json, vocab.json, merges.txt, token_type.json and chat_template.jinja. These assets complement a compatible GGUF; they do not replace it.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `qwen4-pack/`. [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## How to use it

Preserve the tokenizer directory structure. Using an unrelated model’s tokenizer can make input formatting and generated text incompatible with the engine.

[Project overview](../README.md) · [Installation guide](../docs/INSTALL.md)
