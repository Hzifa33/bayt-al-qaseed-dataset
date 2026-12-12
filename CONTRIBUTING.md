<div dir="rtl">

# المساهمة في خزانة بيت القصيد — Contributing

نرحّب بجميع المطوّرين، واللغويين، وباحثي معالجة اللغة العربية الطبيعية (`Arabic NLP`)!

## كيف يمكنك المساهمة؟
- **إضافة SDK بلغات أخرى:** مثل `Rust`، `Go`، `PHP / Laravel`، `Java / Kotlin`، أو `C#` داخل مجلد `sdk/`.
- **إضافة أمثلة عملية:** مشاريع مصغّرة في `examples/` (مثل البحث الدلالي، تصنيف البحور العروضية، أو بوتات تيليجرام/ديسكورد).
- **تحسين خط التحويل (`scripts/export_formats.py`):** دعم صيغ إضافية (مثل `Arrow IPC` أو `DuckDB` أو `Avro`).
- **التدقيق اللغوي والعروضي:** الإبلاغ عن أخطاء التشكيل أو النسبة أو البحور عبر فتح `Issue` موثّق.

## تشغيل الاختبارات محلياً
```bash
python3 -m py_compile scripts/export_formats.py scripts/verify_exports.py sdk/python/bayt_qaseed.py
node --check sdk/javascript/bayt_qaseed.mjs
```

</div>
