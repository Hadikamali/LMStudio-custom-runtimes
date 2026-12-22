# Text tokenization and chat formatting

## Role in this project

The server reads this directory through the tokenizer path in the run configuration. tokenizer.json and vocab.json describe tokenization data; merges.txt supports tokenization, and chat_template.jinja defines message formatting.

## What you get from the release

The release supplies tokenizer.json, vocab.json, merges.txt, token_type.json and chat_template.jinja. A compatible GGUF model is still required.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `qwen4-pack/tokenizer/`. Preserve the directory structure so relative source and data paths remain valid.

[Parent component guide](../README.md) · [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full)
