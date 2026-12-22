# تبدیل متن و قالب گفت‌وگو

## نقش این پوشه در پروژه

tokenizer.json و vocab.json داده‌های توکنایزر را فراهم می‌کنند؛ merges.txt به فرایند توکن‌بندی مربوط است و chat_template.jinja قالب پیام‌ها را نگه می‌دارد. سرور Python مسیر این پوشه را از config دریافت می‌کند.

## بستهٔ دانلودشده چه چیزی به این بخش اضافه می‌کند؟

فایل‌های tokenizer.json، vocab.json، merges.txt، token_type.json و chat_template.jinja را دریافت می‌کنید. این‌ها فایل‌های کمکی پردازش متن‌اند؛ مدل برای اجرا همچنان GGUF جداگانه لازم دارد.

برای دریافت، [ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) را استخراج و مسیر `qwen4-pack/tokenizer/` را باز کنید. ساختار پوشه‌ها را حفظ کنید تا مسیرهای نسبی منابع و داده‌ها به هم نخورد.

[توضیح بخش والد](../README.md)
