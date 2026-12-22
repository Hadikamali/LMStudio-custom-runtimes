# موتور اجرای PolyStrata

## این بخش چیست؟

این پوشه بخش بومیِ اجرای مدل است. محاسبات مدل در فایل اجرایی این پوشه انجام می‌شود؛ کد پایتون در terminal واسط راه‌اندازی و ارتباط با آن است.

## در پروژه چه کاری انجام می‌دهد؟

وقتی router.py مسیر polystrata را انتخاب می‌کند، تنظیمات polystrata-base.json را برای مدل انتخاب‌شده می‌سازد و سرور terminal/serve را اجرا می‌کند. سرور، مسیر strata-poly.exe، توکنایزر و پروفایل expert را از همین تنظیمات دریافت می‌کند. مسیر کتابخانه‌های CUDA 13 هم هنگام نصب اصلاح می‌شود.

## با دانلود بسته چه فایل‌هایی دریافت می‌کنید؟

`strata-poly.exe` برای موتور متنی، `strata-vision.exe` به‌عنوان فایل همراه، `BUILD.json` برای مشخصات build و `profiles/qwen4exp-40x256.prof` برای پروفایل مدل. وجود فایل vision به معنی فعال بودن تصویر در این اتصال نیست؛ router فعلی قابلیت‌های vision/audio/video را غیرفعال اعلام می‌کند.

فایل‌های کامل این بخش را از [دانلود ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) دریافت کنید. بعد از استخراج، پوشهٔ `polystrata/` را باز کنید. [صفحهٔ Release و جزئیات نسخه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## چگونه از این بخش استفاده کنیم؟

برای استفادهٔ معمول نصب‌کننده را اجرا کنید تا مسیرها را تنظیم کند. صرفاً کپی کردن EXE بدون terminal، توکنایزر و کتابخانه‌های CUDA برای این اتصال کافی نیست.

[برگشت به معرفی پروژه](../README.md) · [راهنمای نصب](../docs/INSTALL.md)
