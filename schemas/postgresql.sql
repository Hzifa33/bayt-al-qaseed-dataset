-- Bayt Al-Qaseed Production PostgreSQL 15+ Schema
-- Compatible with `./scripts/import_postgres.sh`

CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE TABLE IF NOT EXISTS eras (
    id SMALLINT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL UNIQUE,
    display_order SMALLINT NOT NULL,
    poet_count INTEGER NOT NULL DEFAULT 0,
    poem_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS meters (
    id SMALLINT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL UNIQUE,
    poem_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS themes (
    id SMALLINT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL UNIQUE,
    poem_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS rhymes (
    id SMALLINT PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    letter TEXT NOT NULL,
    poem_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS poem_types (
    id SMALLINT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL UNIQUE,
    poem_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS collections (
    id SMALLINT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL UNIQUE,
    poem_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS feelings (
    id SMALLINT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    wheel_term TEXT,
    parent_slug TEXT,
    verse_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS poets (
    id INTEGER PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    era_id SMALLINT NOT NULL REFERENCES eras(id),
    era_name TEXT NOT NULL DEFAULT '',
    name TEXT NOT NULL,
    name_vocalized TEXT NOT NULL,
    name_norm TEXT NOT NULL,
    nickname TEXT NOT NULL DEFAULT '',
    dates_hijri TEXT NOT NULL DEFAULT '',
    dates_gregorian TEXT NOT NULL DEFAULT '',
    poem_count INTEGER NOT NULL DEFAULT 0,
    verse_count INTEGER NOT NULL DEFAULT 0,
    bio TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS poems (
    id INTEGER PRIMARY KEY,
    slug TEXT NOT NULL,
    title TEXT NOT NULL,
    poet_id INTEGER NOT NULL REFERENCES poets(id),
    poet_name TEXT NOT NULL DEFAULT '',
    era_id SMALLINT NOT NULL REFERENCES eras(id),
    era_name TEXT NOT NULL DEFAULT '',
    meter_id SMALLINT NOT NULL REFERENCES meters(id),
    meter_name TEXT NOT NULL DEFAULT '',
    theme_id SMALLINT REFERENCES themes(id),
    theme_name TEXT NOT NULL DEFAULT '',
    rhyme_id SMALLINT NOT NULL REFERENCES rhymes(id),
    rhyme_letter TEXT NOT NULL DEFAULT '',
    poem_type_name TEXT NOT NULL DEFAULT '',
    verse_count INTEGER NOT NULL,
    has_diacritics SMALLINT NOT NULL DEFAULT 0,
    is_free_verse SMALLINT NOT NULL DEFAULT 0,
    body TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS featured_verses (
    id INTEGER PRIMARY KEY,
    poem_id INTEGER NOT NULL REFERENCES poems(id),
    poet_id INTEGER NOT NULL REFERENCES poets(id),
    era_id SMALLINT NOT NULL REFERENCES eras(id),
    verse_index INTEGER NOT NULL,
    verse_count INTEGER NOT NULL DEFAULT 0,
    sadr TEXT NOT NULL,
    ajuz TEXT NOT NULL,
    poet_name TEXT NOT NULL,
    era_name TEXT NOT NULL,
    category TEXT NOT NULL,
    tag TEXT NOT NULL
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_poets_era ON poets(era_id, poem_count DESC);
CREATE INDEX IF NOT EXISTS idx_poets_name_trgm ON poets USING GIN (name_norm gin_trgm_ops);
CREATE INDEX IF NOT EXISTS idx_poems_poet ON poems(poet_id);
CREATE INDEX IF NOT EXISTS idx_poems_era_meter ON poems(era_id, meter_id);
CREATE INDEX IF NOT EXISTS idx_poems_theme ON poems(theme_id);
CREATE INDEX IF NOT EXISTS idx_poems_rhyme ON poems(rhyme_id);
CREATE INDEX IF NOT EXISTS idx_poems_title_trgm ON poems USING GIN (title gin_trgm_ops);
CREATE INDEX IF NOT EXISTS idx_poems_body_fts ON poems USING GIN (to_tsvector('arabic', title || ' ' || body));
