# بستهٔ توکنایزر Qwen4

## این بخش چیست؟

مدل، متن خام را مستقیماً مصرف نمی‌کند؛ توکنایزر متن را به شناسهٔ توکن و قالب گفت‌وگو را به ورودی مناسب مدل تبدیل می‌کند. داده‌های مربوط به این مرحله در این پوشه نگهداری می‌شوند.

## در پروژه چه کاری انجام می‌دهد؟

کلید tokenizer در polystrata-base.json به qwen4-pack/tokenizer اشاره می‌کند. نصب‌کننده این مسیر را روی محل واقعی نصب تنظیم می‌کند تا سرور Python بتواند فایل‌های همان توکنایزر را بخواند.

## با دانلود بسته چه فایل‌هایی دریافت می‌کنید؟

زیرپوشهٔ `tokenizer/` شامل `tokenizer.json`، `vocab.json`، `merges.txt`، `token_type.json` و `chat_template.jinja`. این فایل‌ها وزن‌های مدل نیستند و جای GGUF را نمی‌گیرند.

فایل‌های کامل این بخش را از [دانلود ZIP کامل پروژه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/download/v1.0.0-full/LMStudio-custom-runtimes-complete.zip) دریافت کنید. بعد از استخراج، پوشهٔ `qwen4-pack/` را باز کنید. [صفحهٔ Release و جزئیات نسخه](https://github.com/Hadikamali/LMStudio-custom-runtimes/releases/tag/v1.0.0-full).

## چگونه از این بخش استفاده کنیم؟

پوشهٔ tokenizer را با همین ساختار نگه دارید و همراه موتور، نسخهٔ سازگار مدل را انتخاب کنید. جایگزینی آن با توکنایزر مدلی دیگر می‌تواند ورودی و خروجی را ناسازگار کند.

[برگشت به معرفی پروژه](../README.md) · [راهنمای نصب](../docs/INSTALL.md)
