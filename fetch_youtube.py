import json

import requests
import os
# What os is: Python's built-in library for talking to the operating system — reading environment variables, working with file paths, checking running processes

from dotenv import load_dotenv
# So the full chain is: .env file (static, on disk) → load_dotenv() loads it into the process's live environment → os.getenv() reads one value out of that live environment into your code.
# this is for reading my Youtube API key stored in a .env file

load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

def search_videos(query, max_results):
    cache_path = "raw_search_video_output.json"

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            api_data = json.load(f)
    else:
        response = requests.get(
            "https://www.googleapis.com/youtube/v3/search",
            params={
                "part": "snippet",
                "q": query,
                "type": "video",
                "maxResults": max_results,
                "key": API_KEY,
            },
        )
        response.raise_for_status()
        api_data = response.json()

        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(api_data, f, indent=2)

    return [{"id" : item["id"]["videoId"], "title" : item["snippet"]["title"]} for item in api_data["items"]]

def get_video_statistics(search):
    '''
        # once we have all the video IDs in the JSON file, we sent them back to the API to get the Stats
    '''
    cache_path = "raw_video_statistics_output.json"

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            api_data = json.load(f)
    else:
        response = requests.get(
            "https://www.googleapis.com/youtube/v3/videos",
            params = {
                "id": ",".join(videoid["id"] for videoid in search),
                "key": API_KEY,
                "part": "statistics, snippet"
            }
        )
        response.raise_for_status()
        api_data = response.json()

        # The bug is that open() without encoding= silently uses the operating system's default, and it lacks all of the unicode characters in the YouTube titles. The fix is to explicitly set encoding="utf-8" when opening the file for writing, so that all Unicode characters are preserved in the JSON output.
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(api_data, f, indent=2)

    return api_data


# ==========================================================================
# Normalize — same shape as fetch_rss.py produces, so both can share a table
# ==========================================================================

NORMALIZED_PATH = "normalized_youtube_output.json"


def parse_count(statistics, field):
    """Return a stat as an int, or None if the field is missing.

    YouTube sends counts as STRINGS ('959928', not 959928), so they need
    converting before they can go in a numeric database column.
    """
    # Replaces the old "No Value" fallback. A string in a numeric column
    # breaks the insert — None becomes SQL NULL, which is what "missing"
    # should mean. likeCount is absent on 1 of the 10 cached videos.
    value = statistics.get(field)
    if value is None:
        return None
    return int(value)


def normalize_video(item):
    """Flatten one video into the shape we store."""
    snippet = item["snippet"]
    statistics = item["statistics"]
    video_id = item["id"]

    return {
        # source identifies WHICH publisher within the source_type, matching
        # how fetch_rss.py uses the feed name.
        "source": snippet.get("channelTitle", ""),
        "source_type": "youtube",
        # type is a SEPARATE dimension from source_type: source_type says where
        # it came from, type says what kind of content it is. They map 1:1 today,
        # but LLM generation will produce both text and image from one source.
        # React switches on type; attribution and filtering use source_type.
        "type": "video",
        "title": snippet.get("title", ""),
        "url": f"https://www.youtube.com/watch?v={video_id}",
        "author": snippet.get("channelTitle", ""),
        # No date parsing needed here — unlike RSS, YouTube already returns
        # ISO 8601 ('2025-06-30T17:43:32Z'), so it passes straight through.
        "published_at": snippet.get("publishedAt"),
        "body": snippet.get("description", ""),
        # snippet["tags"] is deliberately NOT kept. Measured 2026-10-07: 95% of
        # YouTube tags appear exactly once, and the two sources share 1 tag out
        # of 266, so they're useless as a queryable category. Still preserved in
        # video_statistics.json if ever needed.
        # IDs are stable; channel and video titles can be renamed. Keeping the
        # IDs means any URL form can be rebuilt later.
        "video_id": video_id,
        "channel_id": snippet.get("channelId", ""),
        "view_count": parse_count(statistics, "viewCount"),
        "like_count": parse_count(statistics, "likeCount"),
        "comment_count": parse_count(statistics, "commentCount"),
    }


def normalize_all(video_stats):
    """Turn the raw API response into a list of normalized video dicts."""
    items = []
    for item in video_stats["items"]:
        items.append(normalize_video(item))

    with open(NORMALIZED_PATH, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)

    print(f"wrote {NORMALIZED_PATH}")
    return items


if __name__ == "__main__":
    # READ THIS TO SEE HOW THE SCRIPT RUNS
    search = search_videos("AI generated dog memes", 30)
    video_stats = get_video_statistics(search)
    # the video_stats variable doesn't just contain statistics, it also contains the snippet data for each video, which is why we can pass it to normalize_all() to get the normalized output.
    items = normalize_all(video_stats)

    print(f"\n{len(items)} videos normalized\n")

    for item in items:
        # >: Right-align the text.
        # 12: Set the total field width to 12 characters. If the string or number is shorter than 12 characters, pad the front of it with blank spaces until it reaches a total length of 12.
        print(f"[{item['source']:<20}] {item['title']}")
        print(f"{'':<23}{item['view_count']:>10} views — {item['like_count']} likes — {item['comment_count']} comments")
        print(f"{'':<23}{item['published_at']}")
        print(f"{'':<23}{item['url']}\n")
