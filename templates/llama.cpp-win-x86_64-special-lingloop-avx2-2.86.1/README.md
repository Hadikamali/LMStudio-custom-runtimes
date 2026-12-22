# الگوی ران‌تایم lingloop

## نقش این پوشه در پروژه

این زیرپوشه حالت lingloop را برای LM Studio توصیف می‌کند. router مسیر LingLoop را انتخاب می‌کند و سرور CPU موجود در lingloop را اجرا می‌کند. فایل backend-manifest.json پیش‌نیاز و مشخصات موتور، display-data.json نام نمایشی، و engine-protocol.json مسیر launcher را تعریف می‌کند.

## بستهٔ دانلودشده چه چیزی به این بخش اضافه می‌کند؟

سه فایل JSON الگو را دریافت می‌کنید. این‌ها موتور اجرایی نیستند؛ نصب‌کننده backend اصلی را کپی می‌کند و special-runtime.exe و launcher.json مناسب سیستم را به آن می‌افزاید. نصب‌کنندهٔ گرافیکی فعلی فقط الگوی polystrata را ثبت می‌کند.

برای دریافت، [ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) را استخراج و مسیر `templates/llama.cpp-win-x86_64-special-lingloop-avx2-2.86.1/` را باز کنید. ساختار پوشه‌ها را حفظ کنید تا مسیرهای نسبی منابع و داده‌ها به هم نخورد.

[توضیح بخش والد](../README.md)
