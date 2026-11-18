"""AI-generated reference implementation for RSS ingestion.

Not the project's working script — this exists to compare against fetch_rss.py.

Two stages, deliberately separated:
  Stage 1  fetch each feed -> raw_rss_output.json         (cached; costs HTTP)
  Stage 2  read that file  -> normalized_rss_output.json  (free; always re-runs)

The split means editing normalize_entry costs nothing to re-run: stage 2 reads
the cached raw file instead of making five more HTTP requests. No filtering yet.
"""

import json
import os
from datetime import datetime, timezone

import feedparser

# Post-redirect URLs. Three of these 301'd when the original guesses were used,
# so these are the final destinations — saves a round trip per fetch.
FEEDS = {
    # NOTE: ClickHole's content is explicit (see docs/REFERENCE.md content warning).
    # Kept for testing; decide whether to drop it or gate it behind the safety
    # filter before this feeds a public site.
    "clickhole": "https://www.clickhole.com/feed/",
    "reductress": "https://reductress.com/feed/",
    "hard_times": "https://thehardtimes.net/feed/",
    "betoota": "https://www.betootaadvocate.com/latest/rss/",
    "the_onion": "https://theonion.com/feed/",
}

# Some publishers return 403 to anything that doesn't look like a browser.
# This identifies the bot honestly rather than impersonating one.
USER_AGENT = "SatireFeedBot/0.1"

RAW_PATH = "raw_rss_output.json"
NORMALIZED_PATH = "normalized_rss_output.json"


# ==========================================================================
# Stage 1 — fetch and store raw
# ==========================================================================


def fetch_raw_feed(source_name, url):
    """Fetch one feed and return feedparser's result, ready to serialize."""
    parsed_feed = feedparser.parse(url, agent=USER_AGENT)

    # parse() never raises on HTTP failure. A dead feed just returns with
    # entries == [], which is indistinguishable from "published nothing this
    # week" — so these three checks exist to make failure visible.
    if parsed_feed.bozo:
        print(f"  warning: {source_name} sent malformed XML — {parsed_feed.get('bozo_exception')}")

    # Only 4xx/5xx are actual failures. The earlier version warned on any
    # non-200, which produced a bogus "warning" for three feeds that merely
    # redirect — the note below reports that case properly instead.
    status = parsed_feed.get("status")
    if status and status >= 400:
        print(f"  warning: {source_name} returned HTTP {status}")

    # Worth keeping: this check is how the post-redirect URLs above were
    # found. It also catches a sold-off feed redirecting somewhere unrelated,
    # as SportsPickle's now does.
    final_url = parsed_feed.get("href")
    if final_url and final_url != url:
        print(f"  note: {source_name} redirected to {final_url}")

    # bozo_exception holds an exception object — the one thing in here that
    # json.dump can't serialize. Its text is already printed above, so
    # dropping it loses nothing. pop() rather than del, because well-formed
    # feeds don't have the key at all and del would raise KeyError on those.
    parsed_feed.pop("bozo_exception", None)

    return parsed_feed


# Looping through the FEEDs dictionary which contains the URL to all the websites, extracting the URLs and
# passing it to the fetch_raw_feed function to get the data from the websites.
def fetch_all_raw():
    """Fetch every feed into raw_rss_output.json, keyed by source name."""
    if os.path.exists(RAW_PATH):
        print(f"using cached {RAW_PATH} — delete it to refetch")
        return

    # Keyed by source name rather than a flat list, so the source lives in the
    # structure instead of being injected into each entry. Keeps raw raw.
    raw_by_source = {}
    for source_name, url in FEEDS.items():
        print(f"fetching {source_name}...")
        raw_by_source[source_name] = fetch_raw_feed(source_name, url)

    # encoding is explicit because Windows defaults to cp1252, which can't
    # represent the curly quotes and em dashes these feeds are full of.
    with open(RAW_PATH, "w", encoding="utf-8") as f:
        json.dump(raw_by_source, f, indent=2)

    print(f"wrote {RAW_PATH}")


# ==========================================================================
# Stage 2 — normalize
# ==========================================================================
# Everything below operates on JSON-loaded data: plain dicts and plain lists,
# never FeedParserDicts. Dot access (entry.title) raises AttributeError here,
# which is why these use .get() throughout. Same reason published_parsed
# arrives as a plain list rather than a struct_time.


def parse_published(entry):
    """Return the publish time as an ISO 8601 string, or None if absent."""
    # feedparser already normalized every publisher's date format to UTC and
    # split it into [year, month, day, hour, min, sec, weekday, yearday, dst].
    parsed = entry.get("published_parsed")
    if parsed is None:
        return None
    # [:6] drops weekday/yearday/dst — all derived from the date, not new info.
    # tzinfo is set because those numbers are UTC but don't record that
    # anywhere; without it this would be a naive datetime read as local time.
    return datetime(*parsed[:6], tzinfo=timezone.utc).isoformat()


def extract_body(entry):
    """Return the item's body text. Two tiers in practice, not three."""
    # Four of five sources (ClickHole, Hard Times, Betoota, Onion) put full
    # article text here — 1300-2900 chars.
    content = entry.get("content")
    if content:
        return content[0].get("value", "")
    # Reductress sends neither content nor summary on any item, so an empty
    # string is a valid result rather than an error.
    return entry.get("summary", "")


def normalize_entry(entry, source_name):
    """Flatten one article into the shape we store.

    This dict is effectively the draft Postgres schema — worth revising
    deliberately rather than letting the schema fall out of it by accident.
    """
    return {
        "source": source_name,
        "source_type": "rss",
        # type is a SEPARATE dimension from source_type: source_type says where
        # it came from, type says what kind of content it is. They map 1:1 today,
        # but LLM generation will produce both text and image from one source.
        # React switches on type; attribution and filtering use source_type.
        "type": "text",
        "title": entry.get("title", ""),
        # the above title code is equivalent to d.entries[0].title. entries is a list of dicts, and each dict has a title key (accessed using the .title notation because feedparser returns FeedParserDicts, which support dot access). The .get() method is used to avoid KeyError if the title key is missing.
        "url": entry.get("link", ""),
        "author": entry.get("author", ""),
        "published_at": parse_published(entry),
        "body": extract_body(entry),
        # entry["tags"] is deliberately NOT kept. Measured 2026-10-07: 89% of RSS
        # tags appear exactly once, the two sources share 1 tag out of 266, and
        # some aren't categories at all ('Vol 62: Issue 39' is The Onion's print
        # issue number). A tag-based political filter would also have wrongly
        # dropped 13 compliant ClickHole articles, since ClickHole tags its whole
        # output 'News'. Still preserved in raw_rss_output.json if ever needed.
    }


def normalize_from_raw_file():
    """Read raw_rss_output.json and write normalized_rss_output.json.

    Reads from disk rather than taking stage 1's return value, so the input is
    plain JSON-loaded dicts on every run — not FeedParserDicts on the first
    run and plain dicts on every run after.
    """
    with open(RAW_PATH, "r", encoding="utf-8") as f:
        raw_by_source = json.load(f)

    items = []
    for source_name, raw_feed in raw_by_source.items():
        for entry in raw_feed.get("entries", []):
            items.append(normalize_entry(entry, source_name))

    # Deliberately no "skip if file exists" check here. Stage 2 is local string
    # work on ~57 items, so it should always re-run — otherwise editing
    # normalize_entry would silently have no effect, which is the exact
    # problem this two-stage split exists to fix.
    with open(NORMALIZED_PATH, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)

    print(f"wrote {NORMALIZED_PATH}")
    return items


if __name__ == "__main__":
    fetch_all_raw()
    items = normalize_from_raw_file()

    print(f"\n{len(items)} items normalized\n")

    for item in items:
        print(f"[{item['source']:<11}] {item['title']}")
        print(f"{'':<14}{item['published_at']} — {len(item['body'])} chars")
        print(f"{'':<14}{item['url']}\n")
