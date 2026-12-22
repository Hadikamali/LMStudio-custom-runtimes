# موتور مستقل LingLoop

## این بخش چیست؟

این پوشه سرور LingLoop را نگه می‌دارد؛ در بستهٔ فعلی این مسیر برای اجرای CPU در نظر گرفته شده است.

## در پروژه چه کاری انجام می‌دهد؟

نصب‌کنندهٔ اصلی install.py مسیر مدل LingLoop را از کاربر می‌گیرد و آدرس llama-server.exe را در engines.json ذخیره می‌کند. router.py در حالت lingloop یا پس از تطبیق مدل در حالت auto، این سرور را اجرا می‌کند. پیش از اجرا، --help سرور خوانده می‌شود تا گزینه‌های ناسازگار LM Studio حذف شوند.

## با دانلود بسته چه فایل‌هایی دریافت می‌کنید؟

فایل بومی `llama-server.exe` متعلق به همین موتور. فایل مدل GGUF داخل این پوشه یا Release نیست و باید جداگانه تهیه شود.

فایل‌های کامل این بخش را از [دانلود ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) دریافت کنید. بعد از استخراج، پوشهٔ `lingloop/` را باز کنید. [صفحهٔ Release و جزئیات نسخه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## چگونه از این بخش استفاده کنیم؟

این بخش مربوط به نصب چندران‌تایمی install.py است. نصب‌کنندهٔ گرافیکی فعلی فقط PolyStrata را ثبت می‌کند و LingLoop را خودکار نصب نمی‌کند.

[برگشت به معرفی پروژه](../README.md) · [راهنمای نصب](../docs/INSTALL.md)
