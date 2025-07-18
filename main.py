from utils.fetch_links import get_video_links
from utils.download_convert import download_video_with_metadata
from utils.zipper import zip_videos
from utils.video_searcher import search_youtube_videos_from_excel
import pandas as pd
import os

DOWNLOAD_DIR = "downloads"
BATCH_DIR = "batches"
LOG_PATH = "logs/video_metadata.xlsx"
KEYWORD_FILE = "keywords_input.xlsx"
KEYWORD_MODE = False
NUM_VIDEOS_PER_KEYWORD = 4


PLAYLIST_URL = "https://youtube.com/playlist?list=PLFwM7ObiQ87-JBIg5utyt2JM__OraoHWW&si=hbxTzuTFctqXKh7b"


def ensure_dirs():
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    os.makedirs(BATCH_DIR, exist_ok=True)
    os.makedirs("logs", exist_ok=True)

def run_video_pipeline():
    ensure_dirs()
    links = []

    if KEYWORD_MODE:
        links = search_youtube_videos_from_excel(KEYWORD_FILE, NUM_VIDEOS_PER_KEYWORD)
    else:
        links = get_video_links(PLAYLIST_URL)

    metadata_list = []
    for link in links:
        try:
            data = download_video_with_metadata(link, DOWNLOAD_DIR)
            metadata_list.append(data)
        except Exception as e:
            print(f"Error downloading {link}: {e}")

    if metadata_list:
        df = pd.DataFrame(metadata_list)
        df.to_excel(LOG_PATH, index=False)

    zip_videos(DOWNLOAD_DIR, os.path.join(BATCH_DIR, "batch_1.zip"))

if __name__ == "__main__":
    run_video_pipeline()
