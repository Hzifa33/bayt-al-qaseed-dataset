<div dir="rtl">

# المساهمة

نرحّب بمساهمات المطوّرين والباحثين في تطوير هذا المستودع، ومن ذلك:

- إضافة مكتبات قراءة بلغات إضافية داخل `sdk/` (مثل `Go` أو `Rust` أو `PHP` أو `Kotlin`).
- إضافة أمثلة عملية في `examples/`.
- تحسين سكربتات التحويل أو إضافة صيغ جديدة في `scripts/`.
- الإبلاغ عن أخطاء النصوص أو التشكيل أو التصنيف عبر فتح `Issue`.

## التحقّق قبل إرسال التعديلات

```bash
python3 -m py_compile scripts/export_formats.py scripts/verify_exports.py sdk/python/bayt_qaseed.py
node --check sdk/javascript/bayt_qaseed.mjs
```

</div>
