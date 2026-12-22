# الگوهای معرفی ران‌تایم به LM Studio

## این بخش چیست؟

این پوشه موتور محاسباتی ندارد؛ اطلاعاتی دارد که به LM Studio می‌گوید یک ران‌تایم چه نامی دارد، با چه محیطی سازگار است و کدام فایل باید برای اجرای آن فراخوانی شود.

## در پروژه چه کاری انجام می‌دهد؟

نصب‌کننده فایل‌های backend اصلی CUDA 12 را کپی می‌کند، metadata مربوط به حالت انتخاب‌شده را روی آن قرار می‌دهد و launcher.json و special-runtime.exe را اضافه می‌کند. Launcher.cs تنظیمات launcher.json را می‌خواند و router.py را در حالت auto، bonsai، lingloop یا polystrata اجرا می‌کند.

## با دانلود بسته چه فایل‌هایی دریافت می‌کنید؟

چهار زیرپوشهٔ الگو، هرکدام با `backend-manifest.json`، `display-data.json` و `engine-protocol.json`. فایل‌های موتور و launcher.json نهایی هنگام نصب از منابع و مسیرهای واقعی ساخته می‌شوند.

فایل‌های کامل این بخش را از [دانلود ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) دریافت کنید. بعد از استخراج، پوشهٔ `templates/` را باز کنید. [صفحهٔ Release و جزئیات نسخه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## چگونه از این بخش استفاده کنیم؟

فایل‌های الگو را به‌تنهایی به‌عنوان ران‌تایم آماده استفاده نکنید. از نصب‌کننده استفاده کنید؛ صرف تغییر displayName در JSON نیز موتور زیربنایی را تغییر نمی‌دهد.

[برگشت به معرفی پروژه](../README.md) · [راهنمای نصب](../docs/INSTALL.md)
