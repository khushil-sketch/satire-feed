-- Schema for the posts table. Run in Supabase's SQL editor.
-- Decisions referenced (A1–A6) are in docs/REFERENCE.md §6.

-- A1: one table for every kind of post. Columns that only some types have
-- (body, the YouTube stats) are nullable instead of living in separate tables.
CREATE TABLE posts (

    -- A4: surrogate key. BIGSERIAL = BIGINT that auto-fills 1, 2, 3...
    -- You never insert this column; Postgres assigns it.
    id              BIGSERIAL PRIMARY KEY,

    -- What kind of content: picks the React card.
    -- CHECK rejects any value outside the list, so a typo like 'vidoe'
    -- errors at insert time instead of producing a card React can't render.
    type            TEXT NOT NULL
                    CHECK (type IN ('text', 'video', 'image')),

    -- Where it came from: drives attribution and the feed mixing rule.
    source_type     TEXT NOT NULL
                    CHECK (source_type IN ('rss', 'youtube', 'llm')),

    -- Which publisher/channel within that source_type, e.g. 'hard_times'.
    source          TEXT NOT NULL,

    -- Nullable: an image can have no caption, like an Instagram photo.
    -- Text posts must have one — enforced by the CHECK at the bottom.
    title           TEXT,

    -- A5: no two rows may share a url. NULL is allowed (generated posts have
    -- no source url), and Postgres treats NULLs as never equal, so any number
    -- of NULL-url rows can exist.
    url             TEXT UNIQUE,

    author          TEXT,

    -- NULL for title-only articles (Reductress), videos and images.
    body            TEXT,

    -- TIMESTAMPTZ = timestamp WITH time zone. Feeds come from different
    -- countries, so a time without a zone would be ambiguous.
    -- Display only: the feed is NOT sorted by this (A2).
    published_at    TIMESTAMPTZ,

    -- When our script stored the row. DEFAULT now() means: if the INSERT
    -- doesn't mention this column, Postgres fills in the current time.
    -- NOT NULL + DEFAULT = it can never be missing.
    fetched_at      TIMESTAMPTZ NOT NULL DEFAULT now(),

    -- A2: sort key, assigned later by the reshuffle step. NULL right after
    -- insert, until the reshuffle runs.
    feed_position   INTEGER,

    -- YouTube-only columns. NULL for every other source_type.
    video_id        TEXT,
    channel_id      TEXT,
    -- BIGINT, not INTEGER: INTEGER tops out at ~2.1 billion and popular
    -- videos pass that in views.
    view_count      BIGINT,
    like_count      BIGINT,
    comment_count   BIGINT,

    -- Table-level CHECK: it involves two columns, so it can't sit on one.
    -- Reads as "either this isn't a text post, or it has a title" —
    -- i.e. IF type = 'text' THEN title IS NOT NULL. Videos and images
    -- satisfy the first half, so they're free to have no title.
    CONSTRAINT text_posts_have_title
        CHECK (type <> 'text' OR title IS NOT NULL)
);

-- A2: the API's main query is ORDER BY feed_position LIMIT 20 OFFSET ...
-- An index keeps that fast as the table grows. (url already has one,
-- created automatically by UNIQUE.)
CREATE INDEX posts_feed_position_idx ON posts (feed_position);
