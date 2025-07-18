import yt_dlp

def get_video_links(playlist_url):
    video_urls = []
    ydl_opts = {
        'extract_flat': True,
        'quiet': True,
        'force_generic_extractor': False
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(playlist_url, download=False)
            if 'entries' in info:
                for entry in info['entries']:
                    # Use full video URL if available
                    video_url = entry.get('webpage_url')
                    if video_url:
                        video_urls.append(video_url)
            print(f"[+] Fetched {len(video_urls)} links from playlist.")
        except Exception as e:
            print(f"[!] Failed to fetch playlist: {e}")

    return video_urls
