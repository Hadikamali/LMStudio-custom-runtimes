# کد ساخت و رفتار نصب‌کننده

## این بخش چیست؟

این پوشه برای توسعه‌دهنده‌ای است که می‌خواهد ببیند EXE چه می‌کند یا نصب‌کننده را دوباره بسازد. برنامهٔ گرافیکی و مرحلهٔ تنظیم backend در فایل‌های جداگانه پیاده‌سازی شده‌اند.

## در پروژه چه کاری انجام می‌دهد؟

Setup.cs رابط Windows Forms و استخراج payload را انجام می‌دهد؛ setup.py مسیرها و وابستگی‌ها را بررسی و backend را ابتدا در پوشهٔ موقت ثبت می‌کند. build.py فایل‌های bundle را جمع می‌کند، embed.py Python خصوصی را آماده می‌کند و pack.py آرشیوی را می‌سازد که داخل EXE قرار می‌گیرد.

## با دانلود بسته چه فایل‌هایی دریافت می‌کنید؟

فایل‌های `Setup.cs`، `setup.py`، `build.py`، `embed.py`، `pack.py` و `BUILD-NOTES.md`. موتورهای اصلی ورودیِ build هستند و باید از پوشه‌های دیگر بستهٔ کامل تهیه شوند.

فایل‌های کامل این بخش را از [دانلود ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) دریافت کنید. بعد از استخراج، پوشهٔ `installer-source/` را باز کنید. [صفحهٔ Release و جزئیات نسخه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## چگونه از این بخش استفاده کنیم؟

ابتدا BUILD-NOTES.md را بخوانید. مسیرهای قدیمی داخل اسکریپت‌های build باید با محیط ساخت شما تطبیق داده شوند؛ این پوشه به‌تنهایی یک build قابل‌حمل و بدون ورودی خارجی نیست.

[برگشت به معرفی پروژه](../README.md) · [راهنمای نصب](../docs/INSTALL.md)
