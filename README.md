# Folder Organizer

A simple Python script that organizes files in a folder into categorized subfolders (`Images`, `Videos`, `Music`, `Docs`, and `Others`) based on their file extensions. Subfolders already inside the target directory are skipped.

## How to Run

1. Open `organizer.py` and set the `FOLDER` variable to the path of the folder you want to organize (defaults to `"test"`).
2. Run the script:
   ```bash
   python organizer.py
   ```

## Supported File Types

| Category | Extensions |
| --- | --- |
| **Images** | `.jpg`, `.jpeg`, `.png`, `.gif` |
| **Videos** | `.mp4`, `.mkv`, `.mov` |
| **Music** | `.mp3`, `.wav` |
| **Docs** | `.pdf`, `.txt`, `.docx` |
| **Others** | Any other file extension |
