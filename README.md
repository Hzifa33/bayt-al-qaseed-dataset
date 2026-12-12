<div dir="rtl" align="center">

<img src="assets/hero-banner.png" alt="بيت القصيد — قاعدة بيانات الشعر العربي المفتوحة" width="100%" />

<br />

### ✦ قاعدة بيانات «بيت القصيد» — متاحةٌ بصيغ متعدّدة للمطوّرين والباحثين ✦

<p>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/tag/v1.0.0"><img src="assets/badges/hero-release.png" width="162" height="28" alt="الإصدار الرسمي v1.0.0" /></a>
  <a href="#formats"><img src="assets/badges/hero-formats.png" width="248" height="28" alt="صيغ متعدّدة: SQLite · JSON · Parquet" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/actions/workflows/build-and-publish-dataset.yml"><img src="assets/badges/hero-workflow.png" width="171" height="28" alt="بناء آلي عبر GitHub Actions" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed"><img src="assets/badges/hero-app.png" width="230" height="28" alt="تطبيق بيت القصيد" /></a>
</p>

<p>
  <a href="#about">عن القاعدة</a> &nbsp;•&nbsp;
  <a href="#stats">الإحصاءات</a> &nbsp;•&nbsp;
  <a href="#formats">الصيغ والتحميل</a> &nbsp;•&nbsp;
  <a href="#schema">بنية البيانات</a> &nbsp;•&nbsp;
  <a href="#usage">الاستخدام</a> &nbsp;•&nbsp;
  <a href="#workflow">الأتمتة والهيكل</a> &nbsp;•&nbsp;
  <a href="README.en.md">English</a>
</p>

</div>

---

<div dir="rtl">

<a id="about"></a>

## <img src="assets/icons/database.svg" width="22" height="22" alt="" /> &nbsp;عن القاعدة

يجمع هذا المستودع قاعدة بيانات مشروع **[بيت القصيد](https://github.com/Hzifa33/bayt-al-qaseed)** ويقدّمها بصيغٍ قياسية مفتوحة تلائم المطوّرين والباحثين؛ لتسهيل بناء التطبيقات، ومواقع الويب، ومحرّكات البحث، ومشاريع معالجة اللغة العربية دون الحاجة إلى التعامل المباشر مع بنية التخزين المضغوطة الخاصة بالتطبيق.

تُحوَّل القاعدة وتُفحَص وتُنشر تلقائياً عبر `GitHub Actions` إلى حزمٍ جاهزة بصيغ `SQLite` و`JSONL` و`JSON` و`Parquet` و`CSV` والنصّ الصريح، مرفقةً بمخطّطات قواعد البيانات ومكتبات قراءة خفيفة وأمثلة عملية.

> <img src="assets/icons/sparkles.svg" width="16" height="16" alt="" /> &nbsp;**جداول مرجعية وعيّنات جاهزة للتجربة**
>
> تتوفّر جداول العصور والبحور والقوافي والأغراض وأطلس المشاعر وعيون القصيد في [`data/taxonomies/`](data/taxonomies/)، كما تتوفّر عيّنات حقيقية من مئة قصيدة في [`samples/`](samples/) للتجربة الفورية قبل تحميل الحزمة الكاملة.

---

<a id="stats"></a>

## <img src="assets/icons/bar-chart.svg" width="22" height="22" alt="" /> &nbsp;إحصاءات القاعدة

<div align="center">

<p>
  <img src="assets/badges/stat-verses.png" width="140" height="22" alt="الأبيات الشعرية: ٥٬٦٢٦٬٣٣٦" />
  <img src="assets/badges/stat-poems.png" width="132" height="22" alt="القصائد الكاملة: ٣٣٨٬١٣٤" />
  <img src="assets/badges/stat-poets.png" width="136" height="22" alt="الشعراء والشاعرات: ١٧٬٢٤٤" />
  <img src="assets/badges/stat-eras.png" width="122" height="22" alt="العصور الأدبية: ١٣ عصراً" />
  <img src="assets/badges/stat-meters.png" width="127" height="22" alt="البحور العروضية: ٤٧ بحراً" />
  <img src="assets/badges/stat-feelings.png" width="135" height="22" alt="أطلس المشاعر: ١٢٧ شعوراً" />
</p>

</div>

- <img src="assets/icons/scroll.svg" width="16" height="16" alt="" /> &nbsp;**٥٬٦٢٦٬٣٣٦ بيتاً شعرياً** — مقسّمةً إلى صدرٍ وعجز مع حفظ التشكيل الكامل.
- <img src="assets/icons/book-open.svg" width="16" height="16" alt="" /> &nbsp;**٣٣٨٬١٣٤ قصيدةً** — منزوعة التكرار ومصنّفةً حسب العصر والبحر والغرض والرويّ.
- <img src="assets/icons/feather.svg" width="16" height="16" alt="" /> &nbsp;**١٧٬٢٤٤ شاعراً وشاعرة** — مع السير الذاتية والتواريخ وإحصاءات الدواوين.
- <img src="assets/icons/compass.svg" width="16" height="16" alt="" /> &nbsp;**١٣ عصراً · ٤٧ بحراً · ٣٣ رويّاً · ١٠ أغراض** — بجداول علائقية وملفات `JSON` مستقلة.
- <img src="assets/icons/sparkles.svg" width="16" height="16" alt="" /> &nbsp;**١٢٧ شعوراً في أطلس المشاعر و١٧٢ بيتاً من عيون الشعر** — مع معجم الكلمات المفتاحية المرتبط بها.

---

<a id="formats"></a>

## <img src="assets/icons/download.svg" width="22" height="22" alt="" /> &nbsp;الصيغ المتوفرة والتحميل

جميع ملفات الإصدار **`v1.0.0`** متاحة للتحميل المباشر مع بصمات التحقّق `SHA-256` في [صفحة الإصدار](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/tag/v1.0.0):

<div align="center">

<p>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/tag/v1.0.0"><img src="assets/badges/dl-all.png" width="149" height="28" alt="جميع الصيغ v1.0.0" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/bayt-al-qaseed-plain.db.xz"><img src="assets/badges/dl-sqlite.png" width="169" height="28" alt="تحميل SQLite — 189 MB" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems.jsonl.zst"><img src="assets/badges/dl-jsonl.png" width="170" height="28" alt="تحميل JSONL — 167 MB" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems.parquet"><img src="assets/badges/dl-parquet.png" width="177" height="28" alt="تحميل Parquet — 162 MB" /></a>
</p>

</div>

| الصيغة | الملفات | الحجم | الاستخدام الأنسب |
|---|---|---:|---|
| **SQLite القياسية** | `bayt-al-qaseed-plain.db.xz` | `189 MB` | التطبيقات والخوادم والبحث النصّي الفوري `FTS5` بنص `UTF-8` صريح |
| **SQLite المضغوطة** | `bayt-al-qaseed-compact.db.xz` | `181 MB` | تطبيقات الهواتف والبيئات محدودة المساحة |
| **JSONL** | `poems.jsonl.zst` · `verses.jsonl.zst` · `poets.jsonl.gz` | `167` / `175` / `7.5 MB` | القراءة المتدفّقة، `Node.js`، `MongoDB`، والفهرسة |
| **JSON** | `poems-by-era-json.tar.zst` · `poets.json.gz` · `taxonomies.json` | `162` / `7.5 MB` | تطبيقات الويب وتحميل كلّ عصرٍ أدبي على حدة |
| **Apache Parquet** | `poems.parquet` · `verses.parquet` · `poets.parquet` | `162` / `165` / `6.5 MB` | `DuckDB`، `Pandas`، `Polars`، و`Hugging Face Datasets` |
| **CSV** | `poems.csv.zst` · `verses.csv.zst` · `poets.csv.gz` | `153` / `161` / `7.2 MB` | الاستيراد إلى `PostgreSQL` و`MySQL` وأدوات التحليل |
| **النصّ الصريح** | `corpus-plain-text.txt.zst` | `149 MB` | تدريب النماذج اللغوية ومعالجة النصوص العربية |

> <img src="assets/icons/book-open.svg" width="16" height="16" alt="" /> &nbsp;للتفاصيل وأوامر فكّ الضغط والتحقّق، راجع [دليل الصيغ](docs/FORMATS.md) ومواصفة [الترميز والتطبيع](docs/ENCODING.md).

---

<a id="schema"></a>

## <img src="assets/icons/layers.svg" width="22" height="22" alt="" /> &nbsp;بنية البيانات

<div align="center">

<img src="assets/schema-diagram.png" alt="البنية العلائقية لقاعدة بيانات بيت القصيد" width="100%" />

</div>

<details>
<summary><img src="assets/icons/file-json.svg" width="16" height="16" alt="" /> &nbsp;<b>مثالٌ لبنية القصيدة في JSON / JSONL</b></summary>

```json
{
  "id": 1024,
  "slug": "ala-qadr-ahl-al-azm",
  "title": "عَلى قَدرِ أَهلِ العَزمِ تَأتي العَزائِمُ",
  "poet_id": 15,
  "poet_name": "أبو الطيب المتنبي",
  "era_id": 5,
  "era_name": "العباسي",
  "meter_id": 1,
  "meter_name": "الطويل",
  "theme_name": "قصائد مدح",
  "rhyme_letter": "م",
  "verse_count": 46,
  "has_diacritics": true,
  "is_free_verse": false,
  "verses": [
    {
      "sadr": "عَلى قَدرِ أَهلِ العَزمِ تَأتي العَزائِمُ",
      "ajuz": "وَتَأتي عَلى قَدرِ الكِرامِ المَكارِمُ"
    }
  ]
}
```

</details>

---

<a id="usage"></a>

## <img src="assets/icons/code.svg" width="22" height="22" alt="" /> &nbsp;أمثلة الاستخدام

### <img src="assets/icons/terminal.svg" width="17" height="17" alt="" /> &nbsp;التحميل المباشر
```bash
gh release download v1.0.0 -R Hzifa33/bayt-al-qaseed-dataset -p "bayt-al-qaseed-plain.db.xz" -D downloads/
xz -d downloads/bayt-al-qaseed-plain.db.xz
```

### <img src="assets/icons/code.svg" width="17" height="17" alt="" /> &nbsp;Python
```python
from sdk.python.bayt_qaseed import BaytQaseedDB

with BaytQaseedDB("downloads/bayt-al-qaseed-plain.db") as db:
    for hit in db.search("على قدر أهل العزم", limit=5):
        poem = db.get_poem(hit["id"])
        print(hit["poet_name"], "—", hit["title"])
        print(poem["verses"][0]["sadr"], " / ", poem["verses"][0]["ajuz"])
```

### <img src="assets/icons/zap.svg" width="17" height="17" alt="" /> &nbsp;DuckDB (Parquet)
```python
import duckdb

duckdb.sql("""
    SELECT era_name, COUNT(*) AS poems, SUM(verse_count) AS verses
    FROM 'downloads/poems.parquet'
    GROUP BY era_name
    ORDER BY verses DESC
""").show()
```

### <img src="assets/icons/database.svg" width="17" height="17" alt="" /> &nbsp;PostgreSQL وMongoDB وNode.js
```bash
# استيراد إلى PostgreSQL أو MongoDB
./scripts/import_postgres.sh "postgresql://user:pass@localhost:5432/bayt_al_qaseed" ./downloads
./scripts/import_mongodb.sh "mongodb://localhost:27017/bayt_al_qaseed" ./downloads

# تشغيل واجهة API تجريبية على العيّنات المضمّنة في المستودع
node examples/node_poetry_api.mjs
```

---

<a id="workflow"></a>

## <img src="assets/icons/workflow.svg" width="22" height="22" alt="" /> &nbsp;الأتمتة وهيكل المستودع

<div align="center">

<img src="assets/formats-showcase.png" alt="التحويل الآلي إلى صيغ متعدّدة عبر GitHub Actions" width="100%" />

</div>

<details>
<summary><img src="assets/icons/folder.svg" width="16" height="16" alt="" /> &nbsp;<b>هيكل المستودع والأدوات</b></summary>

- **`.github/workflows/`** — أتمتة تحويل القاعدة والتحقّق منها ونشر الإصدارات، واختبار المكتبات.
- **`scripts/`** — سكربت التصدير متعدّد الصيغ، وفاحص السلامة، وسكربتا الاستيراد لـ `PostgreSQL` و`MongoDB`.
- **`sdk/`** — مكتبات قراءة وتطبيع جاهزة بلغات `Python` و`JavaScript / TypeScript` و`Dart`.
- **`schemas/`** — مخطّطات `SQLite` و`PostgreSQL` و`MySQL` و`JSON Schema`.
- **`examples/`** — أمثلة عملية لـ `DuckDB` و`Hugging Face` و`Node.js` ومجموعة استعلامات `SQL`.
- **`data/taxonomies/` و`samples/`** — الجداول المرجعية الكاملة وعيّنات جاهزة للتجربة المباشرة.

</details>

<details>
<summary><img src="assets/icons/terminal.svg" width="16" height="16" alt="" /> &nbsp;<b>إعادة توليد الصيغ محلياً</b></summary>

```bash
pip install pyarrow zstandard
gh release download corpus-expanded-v1 -R Hzifa33/bayt-al-qaseed -p "bayt_qafiyah_merged.db.xz" -D downloads/
python3 scripts/export_formats.py --input downloads/bayt_qafiyah_merged.db.xz --dist dist --tag v1.0.0
python3 scripts/verify_exports.py --dist dist
```

</details>

---

## <img src="assets/icons/shield.svg" width="22" height="22" alt="" /> &nbsp;الترخيص والمصدر

<div align="center">

الأدوات والمكتبات والمخطّطات مرخّصة برخصة **[MIT](LICENSE)** — ولتفاصيل استخدام النصوص والإسناد الأكاديمي راجع **[إشعار البيانات](DATA_NOTICE.md)**.

أُعدّ هذا المستودع امتداداً لمشروع **[بيت القصيد](https://github.com/Hzifa33/bayt-al-qaseed)** لخدمة اللغة العربية والمطوّرين بواسطة **[hzifa33](https://hzifa33.com)**

<p>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed"><img src="assets/badges/footer-app.png" width="179" height="22" alt="تطبيق بيت القصيد — bayt-al-qaseed" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/tag/v1.0.0"><img src="assets/badges/footer-release.png" width="123" height="22" alt="صفحة الإصدار — v1.0.0" /></a>
  <a href="https://hzifa33.com"><img src="assets/badges/footer-dev.png" width="145" height="22" alt="موقع المطوّر — hzifa33.com" /></a>
</p>

</div>

</div>
