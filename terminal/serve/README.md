# سرور API و اتصال به موتور

## نقش این پوشه در پروژه

serve.server ورودی HTTP را می‌پذیرد، تنظیمات مدل را بارگذاری می‌کند و درخواست تولید را به backend موتور می‌رساند. router.py در این پروژه آن را با --engine strata و config مخصوص اجرای جاری راه‌اندازی می‌کند. پس از آن router سازگاری پاسخ‌های /props و /health با LM Studio را فراهم می‌کند.

## بستهٔ دانلودشده چه چیزی به این بخش اضافه می‌کند؟

کد server.py، ماژول‌های adapter و سرویس، قالب گفت‌وگو و فایل‌های کمکی را دریافت می‌کنید. این بخش به فایل‌های موتور polystrata و بسته‌های site-packages وابسته است و به‌تنهایی یک مدل آمادهٔ اجرا نیست.

برای دریافت، [ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) را استخراج و مسیر `terminal/serve/` را باز کنید. ساختار پوشه‌ها را حفظ کنید تا مسیرهای نسبی منابع و داده‌ها به هم نخورد.

[توضیح بخش والد](../README.md)
