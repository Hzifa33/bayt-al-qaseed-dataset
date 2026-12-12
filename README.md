<div dir="rtl" align="center">

<img src="assets/hero-banner.png" alt="خزانة بيت القصيد — قاعدة بيانات الشعر العربي المفتوحة للمطوّرين والذكاء الاصطناعي" width="100%" />

<br />

### ✦ أضخم خزانةٍ مفتوحة للشعر العربي — جاهزةٌ للبناء البرمجي والذكاء الاصطناعي بـ ٨ صيغ قياسية ✦

<p>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/latest"><img src="assets/badges/hero-release.png" width="164" height="28" alt="الإصدار المفتوح v1.0.0" /></a>
  <a href="#formats"><img src="assets/badges/hero-formats.png" width="178" height="28" alt="8+ صيغ متعددة" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/actions/workflows/build-and-publish-dataset.yml"><img src="assets/badges/hero-workflow.png" width="171" height="28" alt="بناء آلي عبر GitHub Actions" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed"><img src="assets/badges/hero-app.png" width="214" height="28" alt="تطبيق بيت القصيد" /></a>
</p>

<p>
  <a href="#about">عن الخزانة</a> &nbsp;•&nbsp;
  <a href="#stats">الأرقام</a> &nbsp;•&nbsp;
  <a href="#formats">الصيغ والتحميل</a> &nbsp;•&nbsp;
  <a href="#pipeline">أتمتة GitHub Workflow</a> &nbsp;•&nbsp;
  <a href="#schema">المخطّط العلائقي</a> &nbsp;•&nbsp;
  <a href="#quickstart">البدء السريع</a> &nbsp;•&nbsp;
  <a href="#sdks">المكتبات والأمثلة</a> &nbsp;•&nbsp;
  <a href="README.en.md">English README</a>
</p>

</div>

---

<div dir="rtl">

<a id="about"></a>

## <img src="assets/icons/database.svg" width="22" height="22" alt="" /> &nbsp;عن «خزانة بيت القصيد» للمطوّرين

**«خزانة بيت القصيد» (`bayt-al-qaseed-dataset`)** هي المستودع العام الرسمي لقاعدة بيانات مشروع **[بيت القصيد](https://github.com/Hzifa33/bayt-al-qaseed)** — مُصمَّمةٌ خصّيصاً **للمبرمجين، ومطوّري التطبيقات والويب، وباحثي معالجة اللغة العربية الطبيعية (`Arabic NLP`) والنماذج اللغوية (`LLMs`)**.

بدلاً من أن يضطرّ المطوّر إلى فكّ ترميز قاعدة البيانات الثنائية المضغوطة الخاصة بتطبيق أندرويد، يتولّى خطّ الأتمتة في **GitHub Actions** سحب النسخة الرسمية من مستودع **[bayt-al-qaseed](https://github.com/Hzifa33/bayt-al-qaseed)**، وفكّ ترميزها بدقّة تامّة (`UTF-8`)، وتحويلها والتحقّق منها تلقائياً، ثمّ نشرها بـ **٨ صيغٍ برمجية جاهزة للاستخدام الفوري**:

- <img src="assets/icons/database.svg" width="16" height="16" alt="" /> &nbsp;**SQLite القياسية (UTF-8 + FTS5)** و**SQLite المضغوطة للهواتف** (`arabic1b`).
- <img src="assets/icons/file-json.svg" width="16" height="16" alt="" /> &nbsp;**JSONL / NDJSON** للقصائد والشعراء والأبيات (مثالية للبثّ وMongoDB وNode.js) و**JSON مقسّم حسب الـ ١٣ عصراً**.
- <img src="assets/icons/table.svg" width="16" height="16" alt="" /> &nbsp;**Apache Parquet (Zstd)** للاستعلام الفوري عبر `DuckDB` و`Pandas` و`Hugging Face Datasets`.
- <img src="assets/icons/code.svg" width="16" height="16" alt="" /> &nbsp;**CSV القياسية + مخططات PostgreSQL وMySQL + سكربتات استيراد بأمر واحد + متن نصّي لتدريب LLMs**.

> <img src="assets/icons/sparkles.svg" width="16" height="16" alt="" /> &nbsp;**جداول التصنيفات والعيّنات جاهزة مباشرةً داخل المستودع!**
>
> يمكنك تصفّح ملفات العصور، والبحور، والقوافي، والأغراض، وأطلس الـ ١٢٧ شعوراً، وعيون القصيد، وعيّنات من ١٠٠ قصيدة حقيقية بصيغ `JSON / JSONL / CSV / Parquet` فوراً من مجلّدَي [`data/taxonomies/`](data/taxonomies/) و[`samples/`](samples/) دون الحاجة لتحميل الحزمة الكاملة.

---

<a id="stats"></a>

## <img src="assets/icons/bar-chart.svg" width="22" height="22" alt="" /> &nbsp;حجم الموسوعة وتصنيفاتها

<div align="center">

<p>
  <img src="assets/badges/stat-verses.png" width="125" height="22" alt="الأبيات الشعرية: 5.62M" />
  <img src="assets/badges/stat-poems.png" width="135" height="22" alt="القصائد الكاملة: 338,134" />
  <img src="assets/badges/stat-poets.png" width="142" height="22" alt="الشعراء والشاعرات: 17,244" />
  <img src="assets/badges/stat-eras.png" width="125" height="22" alt="العصور الأدبية: 13 عصراً" />
  <img src="assets/badges/stat-meters.png" width="124" height="22" alt="البحور والقوافي: 47 · 33" />
  <img src="assets/badges/stat-feelings.png" width="139" height="22" alt="أطلس المشاعر: 127 شعوراً" />
</p>

</div>

| المقياس | العدد الدقيق | التفاصيل |
|---|---:|---|
| <img src="assets/icons/scroll.svg" width="15" height="15" alt="" /> &nbsp;**الأبيات الشعرية** | **`5,626,336`** | كلّ بيت مقسّم بدقّة إلى **صدر (`sadr`)** و**عجز (`ajuz`)** مع الحفاظ على التشكيل الكامل |
| <img src="assets/icons/book-open.svg" width="15" height="15" alt="" /> &nbsp;**القصائد الكاملة** | **`338,134`** | منزوعة التكرار تماماً ومصنّفة حسب العصر والبحر والرويّ والغرض والنوع |
| <img src="assets/icons/feather.svg" width="15" height="15" alt="" /> &nbsp;**الشعراء والشاعرات** | **`17,244`** | مع أكثر من **١١٬١٣٩ سيرةً ذاتيةً** وتواريخ هجرية وميلادية وإحصاءات الدواوين |
| <img src="assets/icons/compass.svg" width="15" height="15" alt="" /> &nbsp;**التصنيفات العروضية والأدبية** | **`13 · 47 · 33 · 10`** | ١٣ عصراً أدبياً · ٤٧ بحراً عروضياً · ٣٣ رويّاً · ١٠ أغراض شعرية |
| <img src="assets/icons/sparkles.svg" width="15" height="15" alt="" /> &nbsp;**أطلس المشاعر وعيون القصيد** | **`127 · 172`** | شجرة ١٢٧ شعوراً مع معجم جذورها (`feeling_lexicon.json`) + ١٧٢ من روائع الشعر |

---

<a id="formats"></a>

## <img src="assets/icons/download.svg" width="22" height="22" alt="" /> &nbsp;الصيغ المتوفرة والتحميل المباشر

<div align="center">

<p>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/latest"><img src="assets/badges/dl-all.png" width="237" height="28" alt="تحميل جميع الصيغ — Releases v1.0.0" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/latest/download/bayt-al-qaseed-plain.db.xz"><img src="assets/badges/dl-sqlite.png" width="236" height="28" alt="تحميل SQLite Plain + FTS5" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/latest/download/poems.jsonl.zst"><img src="assets/badges/dl-jsonl.png" width="273" height="28" alt="تحميل JSONL Streaming Zstd" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/latest/download/poems.parquet"><img src="assets/badges/dl-parquet.png" width="250" height="28" alt="تحميل Apache Parquet" /></a>
</p>

</div>

| الصيغة | اسم الملف في الإصدار | الاستخدام الأمثل للمطوّرين |
|---|---|---|
| **SQLite القياسية (UTF-8)** | `bayt-al-qaseed-plain.db.xz` | تطبيقات الويب وسطح المكتب والخوادم — نصوص `UTF-8` صريحة + فهارس بحث فوري `FTS5` بأقل من ٥ مللي ثانية |
| **SQLite المضغوطة للهواتف** | `bayt-al-qaseed-compact.db.xz` | تطبيقات `Flutter / Android / iOS` — نسخة `arabic1b` الفائقة الضغط (~190 MB) |
| **NDJSON / JSONL (قصائد)** | `poems.jsonl.zst` | البثّ سطر-بسطر دون استهلاك الذاكرة · `Node.js` · `MongoDB` · `Elasticsearch` |
| **NDJSON / JSONL (شعراء)** | `poets.jsonl.gz` | جميع الـ ١٧٬٢٤٤ شاعراً بسيرهم الذاتية المفكوكة `UTF-8` |
| **NDJSON / JSONL (أبيات)** | `verses.jsonl.zst` | ٥٫٦٢ مليون سطر (بيت لكل سطر) لبناء أنظمة `RAG` والتضمين الشعاعي `Embeddings` |
| **JSON مقسّم بالعصور** | `poems-by-era-json.tar.zst` | ١٣ ملف `JSON` مستقلاً (ملف لكل عصر: الجاهلي، الأموي، العباسي، الأندلسي...) |
| **JSON الموحّد والمرجعي** | `poets.json.gz` · `taxonomies.json` · `featured_verses.json` | مصفوفات `JSON` جاهزة للواجهات الأمامية والـ `REST APIs` |
| **Apache Parquet (Zstd)** | `poems.parquet` · `poets.parquet` · `verses.parquet` | `DuckDB` · `Pandas` · `Polars` · `PySpark` · `Hugging Face Datasets` |
| **CSV القياسية (RFC-4180)** | `poems.csv.zst` · `poets.csv.gz` · `verses.csv.zst` · `featured_verses.csv` | استيراد فوري إلى `PostgreSQL` و`MySQL` والتحليل الإحصائي |
| **متن نصّي للنماذج اللغوية** | `corpus-plain-text.txt.zst` | تدريب النماذج اللغوية العربية (`LLMs`) وتدريب `Tokenizers` |
| **الفهرس وبصمات التحقّق** | `manifest.json` · `SHA256SUMS.txt` | التحقّق التشفيري والأتمتة البرمجية لخطوط البيانات |

> <img src="assets/icons/book-open.svg" width="16" height="16" alt="" /> &nbsp;للمقارنة التفصيلية وأوامر فكّ الضغط، راجع **[دليل الصيغ التفصيلي (`docs/FORMATS.md`)](docs/FORMATS.md)**.

---

<a id="pipeline"></a>

## <img src="assets/icons/workflow.svg" width="22" height="22" alt="" /> &nbsp;أتمتة التحويل عبر GitHub Actions Workflow

<div align="center">

<img src="assets/formats-showcase.png" alt="خط أتمتة التحويل متعدد الصيغ عبر GitHub Actions" width="100%" />

</div>

يتولّى ملف العمل **[`.github/workflows/build-and-publish-dataset.yml`](.github/workflows/build-and-publish-dataset.yml)** كامل دورة حياة البيانات بصورةٍ آليةٍ وقابلة لإعادة الإنتاج بنسبة ١٠٠٪:

```mermaid
flowchart LR
    A["Hzifa33/bayt-al-qaseed\n(corpus-expanded-v1 · v9 XZ)"] --> B["GitHub Actions Runner\nscripts/export_formats.py"]
    B --> C["SQLite Plain + Compact\n(.db.xz + FTS5)"]
    B --> D["JSONL & Era JSON\n(.jsonl.zst / .tar.zst)"]
    B --> E["Apache Parquet\n(Zstd Columnar)"]
    B --> F["CSV & LLM Plain Text\n(.csv.zst / .txt.zst)"]
    C & D & E & F --> G["QA Verifier\nscripts/verify_exports.py"]
    G --> H["GitHub Releases + SHA256SUMS\n+ Auto-commit Taxonomies & Samples"]
```

- **تمريرٌ أحاديّ منخفض الذاكرة (Single-Pass Streaming):** يقرأ كل كتلة `content_block` مرّةً واحدةً فقط ويبثّ جميع الصيغ بالتوازي دون تحميل كامل الموسوعة في الذاكرة.
- **بوابة جودة آلية (`scripts/verify_exports.py`):** تفحص تطابق عدد الأبيات والقصائد والشعراء عبر كل صيغة، وتتحقّق من سلامة الترميز العربي `UTF-8`، وتُشغّل اختبار بحث `FTS5` فعلياً، وتُطابق جميع بصمات `SHA-256` قبل النشر.
- **تحديثٌ تلقائيّ للمستودع:** يُحدّث الـ Workflow تلقائياً مجلّدات `data/taxonomies/` و`samples/` و`data/manifest.json` مع كلّ إصدار.

---

<a id="schema"></a>

## <img src="assets/icons/layers.svg" width="22" height="22" alt="" /> &nbsp;المخطّط العلائقي للبيانات (Database Schema)

<div align="center">

<img src="assets/schema-diagram.png" alt="المخطط العلائقي لقاعدة بيانات خزانة بيت القصيد" width="100%" />

</div>

<details>
<summary><img src="assets/icons/file-json.svg" width="16" height="16" alt="" /> &nbsp;<b>معاينة بنية سجلّ القصيدة في JSON / JSONL</b></summary>

```json
{
  "id": 1024,
  "slug": "ala-qadr-ahl-al-azm",
  "title": "عَلى قَدرِ أَهلِ العَزمِ تَأتي العَزائِمُ",
  "title_norm": "علي قدر اهل العزم تاتي العزايم",
  "poet_id": 15,
  "poet_name": "أبو الطيب المتنبي",
  "era_id": 5,
  "era_name": "العباسي",
  "meter_id": 1,
  "meter_name": "الطويل",
  "theme_id": 3,
  "theme_name": "قصائد مدح",
  "rhyme_id": 24,
  "rhyme_name": "ميم",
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

<a id="quickstart"></a>

## <img src="assets/icons/rocket.svg" width="22" height="22" alt="" /> &nbsp;البدء السريع للمطوّرين (Quick Start)

### <img src="assets/icons/terminal.svg" width="17" height="17" alt="" /> &nbsp;١. التحميل عبر GitHub CLI أو `curl`
```bash
# تحميل النسخة التي تناسب مشروعك فقط (مثلاً: SQLite الجاهزة أو Parquet)
gh release download v1.0.0 -R Hzifa33/bayt-al-qaseed-dataset -p "bayt-al-qaseed-plain.db.xz" -D downloads/
xz -d downloads/bayt-al-qaseed-plain.db.xz

# أو تحميل ملفات Parquet للتحليل والذكاء الاصطناعي
gh release download v1.0.0 -R Hzifa33/bayt-al-qaseed-dataset -p "*.parquet" -D downloads/
```

### <img src="assets/icons/code.svg" width="17" height="17" alt="" /> &nbsp;٢. Python SDK (بحث فوري في ٥٫٦٢ مليون بيت دون أي حزم خارجية!)
```python
from sdk.python.bayt_qaseed import BaytQaseedDB

with BaytQaseedDB("downloads/bayt-al-qaseed-plain.db") as db:
    for hit in db.search("على قدر أهل العزم", limit=5):
        print(f"{hit['poet_name']} — {hit['title']} ({hit['era_name']})")
        poem = db.get_poem(hit["id"])
        print("  ", poem["verses"][0]["sadr"], " ✦ ", poem["verses"][0]["ajuz"])
```

### <img src="assets/icons/zap.svg" width="17" height="17" alt="" /> &nbsp;٣. DuckDB — استعلام تحليلي على ٥٫٦ مليون بيت في أقلّ من ثانية
```python
import duckdb

duckdb.sql("""
    SELECT era_name, COUNT(*) AS poems, SUM(verse_count) AS verses
    FROM 'downloads/poems.parquet'
    GROUP BY era_name
    ORDER BY verses DESC
""").show()
```

### <img src="assets/icons/cpu.svg" width="17" height="17" alt="" /> &nbsp;٤. Hugging Face Datasets / AI & NLP
```python
from datasets import load_dataset

ds = load_dataset("parquet", data_files={"train": "downloads/poems.parquet"})
vocalized = ds["train"].filter(lambda x: x["has_diacritics"] and not x["is_free_verse"])
print(f"قصائد فصحى مشكّلة جاهزة للتدريب: {len(vocalized):,}")
```

### <img src="assets/icons/globe.svg" width="17" height="17" alt="" /> &nbsp;٥. Node.js / TypeScript & تشغيل API تجريبي فوراً
```bash
# يعمل فوراً على العيّنات المضمّنة في المستودع دون أي تحميل مسبق!
node examples/node_poetry_api.mjs
# جرّب: http://localhost:3030/api/random  أو  /api/search?q=الحب
```

### <img src="assets/icons/database.svg" width="17" height="17" alt="" /> &nbsp;٦. استيراد بأمر واحد إلى PostgreSQL أو MongoDB
```bash
# PostgreSQL (ينشئ الجداول وفهارس pg_trgm والبحث العربي ثم يبثّ الـ CSV مباشرة)
./scripts/import_postgres.sh "postgresql://user:pass@localhost:5432/bayt_al_qaseed" ./downloads

# MongoDB (يبثّ JSONL مباشرةً عبر mongoimport)
./scripts/import_mongodb.sh "mongodb://localhost:27017/bayt_al_qaseed" ./downloads
```

---

<a id="sdks"></a>

## <img src="assets/icons/folder.svg" width="22" height="22" alt="" /> &nbsp;هيكل المستودع والمكتبات البرمجية

<div align="center">

![SQLite FTS5](https://img.shields.io/badge/SQLITE3-PLAIN_%26_FTS5-003B57?style=flat-square&logo=sqlite&logoColor=white)
![JSONL](https://img.shields.io/badge/JSONL-ZSTD_STREAMING-C9A663?style=flat-square&logo=json&logoColor=black)
![Apache Parquet](https://img.shields.io/badge/APACHE_PARQUET-COLUMNAR-50ABF1?style=flat-square&logo=apacheparquet&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/POSTGRESQL-DDL_%2B_COPY-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/WORKFLOW-AUTOMATED_CI-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![MIT License](https://img.shields.io/badge/CODE_LICENSE-MIT-2EA043?style=flat-square)

</div>

| المسار | الوصف |
|---|---|
| **[`.github/workflows/`](.github/workflows/)** | خطّ أتمتة تحويل البيانات ونشر الإصدارات (`build-and-publish-dataset.yml`) + اختبارات الـ SDKs (`verify-sdks.yml`) |
| **[`scripts/`](scripts/)** | محرّك التصدير المتدفّق `export_formats.py`، فاحص الجودة `verify_exports.py`، ومستوردات `PostgreSQL` و`MongoDB` |
| **[`sdk/python/`](sdk/python/bayt_qaseed.py)** | مكتبة بايثون بلا اعتماديات خارجية تقرأ كلا النسختين (`Plain` و`Compact arabic1b`) مع المطبّع العربي والبحث الفوري |
| **[`sdk/javascript/`](sdk/javascript/bayt_qaseed.mjs)** | مكتبة `Node.js ESM` مع تعريفات [`TypeScript (types.d.ts)`](sdk/javascript/types.d.ts) لفكّ `arabic1b` وبثّ `JSONL` |
| **[`sdk/dart/`](sdk/dart/arabic_codec.dart)** | المرجع الرسمي لترميز `arabic1b` لتطبيقات `Flutter` و`Dart` |
| **[`schemas/`](schemas/)** | مخططات `SQLite` و`PostgreSQL` و`MySQL` + `JSON Schema (Draft 2020-12)` للقصائد والشعراء |
| **[`examples/`](examples/)** | أمثلة جاهزة لـ `DuckDB`، `Hugging Face`، خادم `Node.js API`، و[`sql_cookbook.sql`](examples/sql_cookbook.sql) |
| **[`data/taxonomies/`](data/taxonomies/)** | ملفات `JSON` خفيفة وجاهزة للتصفّح الفوري (العصور، البحور، القوافي، الأغراض، أطلس ١٢٧ شعوراً، عيون القصيد، `manifest.json`) |
| **[`samples/`](samples/)** | عيّنات حقيقية (١٠٠ قصيدة و٥٠ شاعراً) بجميع الصيغ لتجربة مشروعك فوراً قبل تحميل الحزمة الكاملة |
| **[`docs/`](docs/)** | توثيق تقني عميق: [دليل الصيغ (`FORMATS.md`)](docs/FORMATS.md) ومواصفة الترميز والتطبيع ([`ENCODING.md`](docs/ENCODING.md)) |

---

## <img src="assets/icons/shield.svg" width="22" height="22" alt="" /> &nbsp;الترخيص والإسناد

- جميع الأدوات والسكربتات والـ SDKs والمخططات مرخّصة برخصة **[MIT](LICENSE)**.
- تفاصيل الملكية العامة للتراث الشعري وإرشادات الإسناد الأكاديمي (`BibTeX`) متوفرة في **[`DATA_NOTICE.md`](DATA_NOTICE.md)**.
- يسعدنا استقبال مساهماتكم في إضافة SDKs أو أمثلة جديدة عبر **[`CONTRIBUTING.md`](CONTRIBUTING.md)**.

---

## <img src="assets/icons/link.svg" width="22" height="22" alt="" /> &nbsp;المشروع الأم والتواصل

<div align="center">

جزءٌ من منظومة **[بيت القصيد](https://github.com/Hzifa33/bayt-al-qaseed)** — طُوّر بعنايةٍ لخدمة اللغة العربية وتراثها الشعري ومجتمع المطوّرين بواسطة **[hzifa33](https://hzifa33.com)**

<p>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed"><img src="assets/badges/footer-app.png" width="179" height="22" alt="تطبيق بيت القصيد — bayt-al-qaseed" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/latest"><img src="assets/badges/footer-release.png" width="133" height="22" alt="صفحة الإصدارات v1.0.0" /></a>
  <a href="https://hzifa33.com"><img src="assets/badges/footer-dev.png" width="145" height="22" alt="موقع المطوّر hzifa33.com" /></a>
</p>

</div>

</div>
