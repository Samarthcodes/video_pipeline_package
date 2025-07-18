import pandas as pd

def search_youtube_videos_from_excel(excel_path, top_n=5):
    df = pd.read_excel(excel_path)
    search_links = []
    
    for keyword in df["Keyword"]:
        # Mock behavior: Generate fake YouTube links
        for i in range(top_n):
            search_links.append(f"https://www.youtube.com/watch?v=MOCKID_{keyword.replace(' ', '')}_{i}")
    
    print(f"Generated {len(search_links)} mock video links.")
    return search_links
