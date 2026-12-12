<div dir="rtl">

# دليل الصيغ المتعددة — Bayt Al-Qaseed Dataset Formats

يوفّر خطّ الأتمتة في GitHub Actions كلّ إصدار من موسوعة **بيت القصيد** بـ **٨ صيغ قياسية** تناسب جميع بيئات التطوير وقواعد البيانات والذكاء الاصطناعي، مع بصمات تحقّق `SHA-256` وملف فهرسة آلي `manifest.json`.

---

## مقارنة شاملة بين الصيغ

| الملف في صفحة الإصدارات | الصيغة والضغط | المحتوى | أفضل استخدام |
|---|---|---|---|
| `bayt-al-qaseed-plain.db.xz` | SQLite 3 (UTF-8 + FTS5) · XZ | كل الجداول + نصوص عربية صريحة + 3 فهارس بحث فوري | التطبيقات، الخوادم، SQL، البحث الفوري دون أي فك ترميز إضافي |
| `bayt-al-qaseed-compact.db.xz` | SQLite 3 (`arabic1b`) · XZ | النسخة الفائقة الضغط لتطبيق أندرويد (~190 MB) | تطبيقات Flutter / Android / iOS / الأجهزة محدودة المساحة |
| `poems.jsonl.zst` | NDJSON / JSONL · Zstd | 338,134 قصيدة مع أبياتها (`sadr`, `ajuz`) وكامل التصنيفات | Node.js، MongoDB، Elasticsearch، المعالجة المتدفّقة |
| `poets.jsonl.gz` | NDJSON / JSONL · Gzip | 17,244 شاعراً وشاعرة مع السير الذاتية المفكوكة UTF-8 | فهرسة الشعراء، صفحات الدواوين، قواعد البيانات الوثائقية |
| `verses.jsonl.zst` | NDJSON / JSONL · Zstd | 5,626,336 بيتاً شعرياً (سطر لكل بيت مع `sadr` و`ajuz`) | أنظمة RAG، التضمين الشعاعي (Embeddings)، البحث على مستوى البيت |
| `poems-by-era-json.tar.zst` | JSON Arrays · Tar+Zstd | 13 ملف JSON مستقلاً (ملف لكل عصر أدبي) | تطبيقات الويب، تحميل عصر واحد فقط (الجاهلي، الأندلسي...) |
| `poets.json.gz` | JSON Array · Gzip | مصفوفة JSON موحّدة لجميع الشعراء | تطبيقات الواجهة الأمامية والـ APIs |
| `taxonomies.json` | JSON (غير مضغوط) | العصور، البحور، القوافي، الأغراض، أطلس 127 شعوراً | القوائم المنسدلة والفلاتر في أي تطبيق |
| `featured_verses.json` / `.csv` | JSON & CSV | 172 بيتاً من عيون الشعر العربي والمعلّقات | ميزة «بيت اليوم» وشاشات الترحيب |
| `poems.parquet` / `poets.parquet` / `verses.parquet` | Apache Parquet · Zstd | تخزين عمودي مضغوط فائق السرعة | DuckDB، Pandas، Polars، PySpark، Hugging Face Datasets |
| `poems.csv.zst` / `poets.csv.gz` / `verses.csv.zst` | RFC-4180 UTF-8 CSV | أعمدة قياسية متوافقة مع جميع المحرّكات | PostgreSQL `COPY`، MySQL `LOAD DATA`، R، Excel |
| `corpus-plain-text.txt.zst` | UTF-8 Plain Text · Zstd | متن نصّي منسّق ونظيف لكامل الموسوعة | تدريب النماذج اللغوية العربية (LLMs) و Tokenizers |

---

## أوامر سريعة لفك الضغط

```bash
# فك ضغط ملفات XZ (SQLite)
xz -d bayt-al-qaseed-plain.db.xz

# فك ضغط أو قراءة ملفات Zstd مباشرة دون حفظ نسخة غير مضغوطة
zstd -dc poems.jsonl.zst | head -n 5

# استخراج عصر واحد فقط من أرشيف العصور (مثلاً: العصر الجاهلي)
tar --zstd -xvf poems-by-era-json.tar.zst poems_by_era/01_jahili.json

# التحقّق من سلامة جميع الملفات المحمّلة عبر SHA-256
sha256sum -c SHA256SUMS.txt
```

</div>
