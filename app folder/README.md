# نصب‌کنندهٔ آماده برای کاربر ویندوز

## این بخش چیست؟

این پوشه نقطهٔ شروع نصب است. کاربر عادی برای راه‌اندازی اتصال PolyStrata لازم نیست کد C# را بسازد یا مسیرهای فایل JSON را دستی تغییر دهد؛ فایل EXE این کارها را در قالب یک پنجره انجام می‌دهد.

## در پروژه چه کاری انجام می‌دهد؟

نصب‌کننده مسیر دادهٔ LM Studio و فایل GGUF را می‌گیرد، وجود ران‌تایم‌های لازم را بررسی می‌کند، payload شامل موتور و Python خصوصی را استخراج می‌کند و یک backend جداگانهٔ PolyStrata می‌سازد. نصب چندران‌تایمی Bonsai/LingLoop وظیفهٔ این EXE نیست.

## با دانلود بسته چه فایل‌هایی دریافت می‌کنید؟

`PolyStrata-LMStudio-Setup.exe`، آرشیو `Installer-source.zip` از منابع نصب‌کننده و `SHA256.txt` برای بررسی EXE. خود EXE مستقل است؛ فایل ZIP منبع برای اجرای آن لازم نیست.

فایل‌های کامل این بخش را از [دانلود ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) دریافت کنید. بعد از استخراج، پوشهٔ `app folder/` را باز کنید. [صفحهٔ Release و جزئیات نسخه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## چگونه از این بخش استفاده کنیم؟

ZIP کامل را استخراج کنید، وارد app folder شوید و EXE را اجرا کنید. LM Studio، ران‌تایم CUDA 12 نسخهٔ 2.86.1، کتابخانه‌های CUDA 13 و مدل GGUF سازگار پیش‌نیازند. نصب واقعی مدل روی GPU در این محیط آزمایش نشده است.

[برگشت به معرفی پروژه](../README.md) · [راهنمای نصب](../docs/INSTALL.md)
