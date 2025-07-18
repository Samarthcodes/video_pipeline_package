from download_convert import download_video_with_metadata

url = "https://www.youtube.com/watch?v=IUGzY-ihqWc"  # or any link that failed
output_dir = "test_dl"

result = download_video_with_metadata(url, output_dir)
print(result)
