import os
import zipfile

zip_path = r"e:\DATA_FLOW\Voice_Bot\VoiceFlow_App.zip"
source_dir = r"e:\DATA_FLOW\Voice_Bot"

exclude_dirs = {"venv", "__pycache__", ".git"}
exclude_exts = {".mp3", ".zip"}

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(source_dir):
        # Exclude directories in-place
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for file in files:
            if any(file.endswith(ext) for ext in exclude_exts):
                continue
            if "outputs" in root and file.endswith(".wav"):
                continue
            
            file_path = os.path.join(root, file)
            # Create cleaner archive paths relative to source_dir
            arcname = os.path.relpath(file_path, start=source_dir)
            zipf.write(file_path, os.path.join("VoiceFlow_App", arcname))

print("Zip created successfully!")
