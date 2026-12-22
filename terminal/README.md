# لایهٔ سرور و مدیریت PolyStrata

## این بخش چیست؟

این پوشه ارتباط میان درخواست‌های متنی، توکنایزر و موتور بومی را مدیریت می‌کند. نام terminal به معنی صرفاً یک پنجرهٔ ترمینال نیست؛ کد API و مدیریت مدل هم اینجاست.

## در پروژه چه کاری انجام می‌دهد؟

router.py دستور python -m serve.server --engine strata را با config تولیدشده اجرا می‌کند. سرور به موتور strata متصل می‌شود و router پاسخ‌های /health و /props را برای انتظار LM Studio سازگار می‌کند. ارتباط این دو فرایند روی آدرس loopback انجام می‌شود.

## با دانلود بسته چه فایل‌هایی دریافت می‌کنید؟

کد `serve/` برای API، `strata_control/` برای مدیریت اجرا و تنظیمات، `strata_cli/` و polystrata.py برای ابزارهای خط فرمان، و پوشه‌های bench، data، tools و integrations. داده‌های باینریِ همراه در ZIP کامل موجودند.

فایل‌های کامل این بخش را از [دانلود ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) دریافت کنید. بعد از استخراج، پوشهٔ `terminal/` را باز کنید. [صفحهٔ Release و جزئیات نسخه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## چگونه از این بخش استفاده کنیم؟

برای مسیر نصب LM Studio این کدها را کنار موتور و site-packages نگه دارید. اجرای مستقیم polystrata.py نیازمند config و محیط آمادهٔ همان مدل است؛ داشتن این پوشه به‌تنهایی مدل نصب‌شده ایجاد نمی‌کند.

[برگشت به معرفی پروژه](../README.md) · [راهنمای نصب](../docs/INSTALL.md)
