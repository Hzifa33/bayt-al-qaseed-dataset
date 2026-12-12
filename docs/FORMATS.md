<div dir="rtl">

# دليل الصيغ المتوفرة

يُنشر كلّ إصدار من قاعدة بيانات **بيت القصيد** بعدّة صيغٍ قياسية مرفقة بملفّ `manifest.json` وبصمات `SHA256SUMS.txt`.

## جدول الملفات

| الملف | الصيغة | المحتوى |
|---|---|---|
| `bayt-al-qaseed-plain.db.xz` | `SQLite 3` (`UTF-8` + `FTS5`) | جميع الجداول بنصٍّ عربي صريح وفهارس بحث نصّي جاهزة |
| `bayt-al-qaseed-compact.db.xz` | `SQLite 3` مضغوطة | نسخة الهواتف المضغوطة بترميز البايت الواحد |
| `poems.jsonl.zst` | `JSONL` مضغوط بـ `Zstd` | ٣٣٨٬١٣٤ قصيدة مع الأبيات والتصنيفات الكاملة |
| `verses.jsonl.zst` | `JSONL` مضغوط بـ `Zstd` | ٥٬٦٢٦٬٣٣٦ سطراً (بيتٌ واحد في كلّ سطر) |
| `poets.jsonl.gz` | `JSONL` مضغوط بـ `Gzip` | ١٧٬٢٤٤ شاعراً مع السير الذاتية المفكوكة |
| `poems-by-era-json.tar.zst` | أرشيف `JSON` | ١٣ ملفّ `JSON` مستقلاً حسب العصر الأدبي |
| `poets.json.gz` | مصفوفة `JSON` | جميع الشعراء في ملفّ واحد |
| `taxonomies.json` | `JSON` | العصور والبحور والقوافي والأغراض وأطلس المشاعر |
| `featured_verses.json` / `.csv` | `JSON` و`CSV` | ١٧٢ بيتاً من عيون الشعر العربي |
| `poems.parquet` · `verses.parquet` · `poets.parquet` | `Apache Parquet` | تخزين عمودي للاستعلام السريع والتحليل والنماذج |
| `poems.csv.zst` · `verses.csv.zst` · `poets.csv.gz` | `CSV` (`UTF-8`) | جداول قياسية للاستيراد في `PostgreSQL` و`MySQL` |
| `corpus-plain-text.txt.zst` | نصّ صريح (`UTF-8`) | متن القصائد منسّقاً لتدريب النماذج اللغوية |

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
