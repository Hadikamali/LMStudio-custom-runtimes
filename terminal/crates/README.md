# ابزارهای کمکی Rust

## نقش این پوشه در پروژه

این بخش کد ابزار Rust با نام strata-gguf-preflight را دارد. preflight به بررسی فایل GGUF پیش از ورود به اجرای اصلی مربوط است. این کد از سرور Python و موتور C++ جدا نگهداری می‌شود.

## بستهٔ دانلودشده چه چیزی به این بخش اضافه می‌کند؟

پوشهٔ منبع strata-gguf-preflight را دریافت می‌کنید. وجود سورس Rust به معنی آماده بودن فایل اجرایی آن برای همهٔ سیستم‌ها نیست؛ برای تغییر یا ساخت این ابزار باید فرایند build همان crate را دنبال کنید.

برای دریافت، [ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) را استخراج و مسیر `terminal/crates/` را باز کنید. ساختار پوشه‌ها را حفظ کنید تا مسیرهای نسبی منابع و داده‌ها به هم نخورد.

[توضیح بخش والد](../README.md)
