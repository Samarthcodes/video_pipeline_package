import os
import yt_dlp

def clean_filename(name):
    return "".join(c for c in name if c.isalnum() or c in " ._-").rstrip()

def download_video_with_metadata(url, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'merge_output_format': 'mp4',
        'outtmpl': os.path.join(output_dir, '%(title).70s.%(ext)s'),
        'quiet': False,
        'noplaylist': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = clean_filename(info.get('title', 'unknown'))
            file_path = os.path.join(output_dir, f"{title}.mp4")

            return {
                'title': title,
                'length_minutes': round(info.get('duration', 0) / 60, 2),
                'channel': info.get('uploader'),
                'quality': info.get('format_note', 'unknown'),
                'file_path': file_path
            }
    except Exception as e:
        print(f"[ERROR] Failed to download {url}: {e}")
        return None
