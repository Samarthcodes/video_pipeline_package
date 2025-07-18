import os
import zipfile

def zip_videos(input_folder, output_zip_path):
    with zipfile.ZipFile(output_zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file_name in os.listdir(input_folder):
            if file_name.endswith(".mp4"):
                full_path = os.path.join(input_folder, file_name)
                zipf.write(full_path, arcname=file_name)
                print(f"[+] Added to zip: {file_name}")
    print(f"[✓] Zipped all files into: {output_zip_path}")
