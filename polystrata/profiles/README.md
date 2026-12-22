# Model expert profile

## Role in this project

polystrata-base.json passes qwen4exp-40x256.prof to the engine through --expert-profile. This is model-specific runtime configuration, not model weights or a tokenizer.

## What you get from the release

The release supplies qwen4exp-40x256.prof. Installation rewrites its path for the destination directory. Do not assume the same profile is suitable for a different model.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `polystrata/profiles/`. Preserve the directory structure so relative source and data paths remain valid.

[Parent component guide](../README.md) · [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full)
