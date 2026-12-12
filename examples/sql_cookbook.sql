-- Bayt Al-Qaseed SQL Cookbook (works directly on `bayt-al-qaseed-plain.db`)

-- 1. Instant full-body Arabic search across 5.62M verses (diacritic-insensitive)
SELECT p.id, pt.name AS poet, e.name AS era, p.title, p.verse_count
FROM poems_body_fts f
JOIN poems p  ON p.id = f.rowid
JOIN poets pt ON pt.id = p.poet_id
JOIN eras e   ON e.id = p.era_id
WHERE poems_body_fts MATCH 'علي AND قدر AND اهل AND العزم'
LIMIT 15;

-- 2. Top 20 most prolific poets in Arabic literature
SELECT pt.name, e.name AS era, pt.poem_count, pt.verse_count
FROM poets pt
JOIN eras e ON e.id = pt.era_id
ORDER BY pt.verse_count DESC
LIMIT 20;

-- 3. Literary eras ranked by volume of poetry
SELECT display_order, name, poet_count, poem_count
FROM eras
ORDER BY display_order ASC;

-- 4. Most popular poetic meters (البحور العروضية)
SELECT name, poem_count
FROM meters
WHERE poem_count > 0
ORDER BY poem_count DESC
LIMIT 15;

-- 5. Find vocalized classical poems on a specific meter (الكامل) and rhyme (الميم)
SELECT p.id, pt.name AS poet, p.title, p.verse_count
FROM poems p
JOIN poets pt ON pt.id = p.poet_id
JOIN meters m ON m.id = p.meter_id
JOIN rhymes r ON r.id = p.rhyme_id
WHERE m.name = 'الكامل'
  AND r.letter = 'م'
  AND p.has_diacritics = 1
  AND p.is_free_verse = 0
ORDER BY p.verse_count DESC
LIMIT 20;

-- 6. Random masterpiece ("بيت اليوم" / Verse of the Day)
SELECT sadr, ajuz, poet_name, era_name, category, tag
FROM featured_verses
ORDER BY RANDOM()
LIMIT 1;

-- 7. Explore the 3-level Feelings Atlas tree (7 root emotions -> 127 feelings)
SELECT id, slug, name, wheel_term, parent_slug
FROM feelings
WHERE parent_slug IS NULL OR parent_slug = ''
ORDER BY id;
