# Folder Organizer

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)

A lightweight Python automation script that cleans up any messy folder by sorting its files into categorized subfolders — **Images, Videos, Music, Docs, and Others** — based on file extensions.

Built as part of my daily mini-project streak: small, finished, working tools — one per day.

## ✨ Features

- **One-command cleanup** — point it at a folder, run it, done
- **Smart categorization** — files are matched to categories by extension
- **Safe by design** — subfolders are skipped (never moved), and nothing is ever deleted
- **Zero dependencies** — uses only Python's standard library (`os` + `shutil`)
- **Live feedback** — prints every move it makes, e.g. `photo.jpg -> Images`

## 🗂️ Supported File Types

| Category | Extensions |
| --- | --- |
| **Images** | `.jpg`, `.jpeg`, `.png`, `.gif` |
| **Videos** | `.mp4`, `.mkv`, `.mov` |
| **Music** | `.mp3`, `.wav` |
| **Docs** | `.pdf`, `.txt`, `.docx` |
| **Others** | Any other file extension |

## 🚀 How to Run

1. Open `organizer.py` and set the `FOLDER` variable to the path of the folder you want to organize:

   ```python
   FOLDER = r"C:\Users\YourName\Downloads"
   ```

2. Run the script:

   ```bash
   python organizer.py
   ```

## ⚙️ How It Works

1. `os.listdir()` scans the target folder
2. Each file's extension is extracted with `os.path.splitext()` and matched against the category table
3. Category subfolders are created on demand (`os.makedirs(..., exist_ok=True)`)
4. Files are moved with `shutil.move()`; folders are skipped via an `os.path.isfile()` guard

Want more categories? Just extend the `TYPES` dictionary at the top of `organizer.py`.

## 👨‍💻 Author

**Prasad Kumar Pradhan** — CSE (AI & ML) undergraduate at GITA Autonomous College, Bhubaneswar.

- GitHub: [@prasadkumar13](https://github.com/prasadkumar13)
- LinkedIn: [prasad-kumar](https://www.linkedin.com/in/prasad-kumar-b47bb7378)
