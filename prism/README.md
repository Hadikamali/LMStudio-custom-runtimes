# موتور Prism برای مسیر Bonsai

## این بخش چیست؟

این پوشه مجموعهٔ باینری‌های موتور مبتنی بر llama.cpp را در خود دارد که در تنظیمات این پروژه برای مسیر Bonsai استفاده می‌شود.

## در پروژه چه کاری انجام می‌دهد؟

در install.py کلید bonsai به prism/llama-server.exe اشاره می‌کند. router.py با انتخاب مسیر bonsai، DLLهای موتور و کتابخانه‌های vendor CUDA 12 را در PATH فرایند قرار می‌دهد و سرور را اجرا می‌کند. گزینه‌های ورودی نیز با --help همین نسخه تطبیق داده می‌شوند.

## با دانلود بسته چه فایل‌هایی دریافت می‌کنید؟

سرور `llama-server.exe`، کتابخانه‌هایی مانند `ggml-cuda.dll` و `llama.dll`، و ابزارهای همراه مانند `llama-cli.exe` و `llama-quantize.exe`. همهٔ این ابزارها برای اجرای مسیر سرور فراخوانی نمی‌شوند؛ بخشی از bundle همراه‌اند.

فایل‌های کامل این بخش را از [دانلود ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) دریافت کنید. بعد از استخراج، پوشهٔ `prism/` را باز کنید. [صفحهٔ Release و جزئیات نسخه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## چگونه از این بخش استفاده کنیم؟

موتور و DLLهای وابسته را کنار هم نگه دارید. برای مسیر Bonsai از تنظیمات نصب اصلی استفاده کنید؛ عوض کردن تنها llama-server.exe ممکن است سازگاری نسخه‌های DLL را به هم بزند.

[برگشت به معرفی پروژه](../README.md) · [راهنمای نصب](../docs/INSTALL.md)
