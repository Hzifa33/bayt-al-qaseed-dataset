<div dir="rtl">

# دليل الصيغ المتوفرة

يُنشر كلّ إصدار من قاعدة بيانات **بيت القصيد** بعدّة صيغٍ قياسية مرفقة بملفّ `manifest.json` وبصمات `SHA256SUMS.txt`.

## قواعد SQLite
- **`bayt-al-qaseed-plain.db.xz`** (`189 MB`) — جميع الجداول بنصٍّ عربي صريح (`UTF-8`) وفهارس بحث نصّي فوري (`FTS5`).
- **`bayt-al-qaseed-compact.db.xz`** (`181 MB`) — نسخة الهواتف المضغوطة بترميز البايت الواحد.

## ملفات JSONL
- **`poems.jsonl.zst`** (`167 MB`) — ٣٣٨٬١٣٤ قصيدة مع الأبيات والتصنيفات الكاملة.
- **`verses.jsonl.zst`** (`175 MB`) — ٥٬٦٢٦٬٣٣٦ سطراً (بيتٌ واحد في كلّ سطر).
- **`poets.jsonl.gz`** (`7.5 MB`) — ١٧٬٢٤٤ شاعراً مع السير الذاتية المفكوكة.

## ملفات JSON
- **`poems-by-era-json.tar.zst`** (`162 MB`) — ١٣ ملفّ `JSON` مستقلاً حسب العصر الأدبي.
- **`poets.json.gz`** (`7.5 MB`) — جميع الشعراء في مصفوفة واحدة.
- **`taxonomies.json`** و**`featured_verses.json`** — العصور والبحور والقوافي والأغراض وأطلس المشاعر و١٧٢ من عيون الشعر.

## ملفات Apache Parquet
- **`poems.parquet`** (`162 MB`) · **`verses.parquet`** (`165 MB`) · **`poets.parquet`** (`6.5 MB`) — تخزين عمودي للاستعلام السريع والتحليل والنماذج.

## ملفات CSV والنصّ الصريح
- **`poems.csv.zst`** (`153 MB`) · **`verses.csv.zst`** (`161 MB`) · **`poets.csv.gz`** (`7.2 MB`) · **`featured_verses.csv`** — جداول قياسية للاستيراد في `PostgreSQL` و`MySQL`.
- **`corpus-plain-text.txt.zst`** (`149 MB`) — متن القصائد منسّقاً لتدريب النماذج اللغوية.

## أوامر فكّ الضغط والتحقّق

```bash
# فكّ ضغط SQLite
xz -d bayt-al-qaseed-plain.db.xz

# قراءة ملفّ Zstd مباشرةً دون فكّه على القرص
zstd -dc poems.jsonl.zst | head -n 5

# استخراج عصرٍ واحد من أرشيف العصور
tar --zstd -xvf poems-by-era-json.tar.zst poems_by_era/01_jahili.json

# التحقّق من سلامة الملفات
sha256sum -c SHA256SUMS.txt
```

</div>
