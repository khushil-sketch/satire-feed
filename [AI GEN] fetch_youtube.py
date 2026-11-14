import os

import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

SEARCH_QUERY = "AI generated satire meme"
MAX_RESULTS = 10


def search_videos(query, max_results):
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
    return [item["id"]["videoId"] for item in response.json()["items"]]


def get_video_stats(video_ids):
    response = requests.get(
        "https://www.googleapis.com/youtube/v3/videos",
        params={
            "part": "snippet,statistics",
            "id": ",".join(video_ids),
            "key": API_KEY,
        },
    )
    response.raise_for_status()
    return response.json()["items"]


if __name__ == "__main__":
    video_ids = search_videos(SEARCH_QUERY, MAX_RESULTS)
    videos = get_video_stats(video_ids)

    videos.sort(key=lambda v: int(v["statistics"]["viewCount"]), reverse=True)

    for video in videos:
        title = video["snippet"]["title"]
        views = video["statistics"]["viewCount"]
        video_id = video["id"]
        link = f"https://www.youtube.com/watch?v={video_id}"
        print(f"{views:>12} views — {title} — {link}")
