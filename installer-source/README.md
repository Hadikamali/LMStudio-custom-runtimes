# Installer implementation and build scripts

## What is this component?

These sources explain how the standalone EXE is built and how it changes the destination configuration. The GUI and backend-registration steps are separate.

## How it fits into the project

Setup.cs implements Windows Forms and payload extraction. setup.py validates dependencies and registers the backend through a staging directory. build.py gathers the bundle, embed.py configures private Python, and pack.py creates the embedded payload archive.

## What the download includes

Setup.cs, setup.py, build.py, embed.py, pack.py and BUILD-NOTES.md. Native engine inputs must come from the other directories in the complete release.

[Download the complete ZIP](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) and extract `installer-source/`. [Release details](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## How to use it

Read BUILD-NOTES.md before building. The scripts retain original machine-specific paths that need adjustment; this directory alone is not a fully portable, self-contained build input.

[Project overview](../README.md) · [Installation guide](../docs/INSTALL.md)
