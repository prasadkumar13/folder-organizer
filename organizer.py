import os
import shutil

# the folder we want to clean (safe test folder for now)
FOLDER = "test"

# which file ending belongs to which category
TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Music": [".mp3", ".wav"],
    "Docs": [".pdf", ".txt", ".docx"],
}

# look at every file in the folder, print its name
for file in os.listdir(FOLDER):
    # skip folders — only sort actual files
    if not os.path.isfile(os.path.join(FOLDER, file)):
        continue

    # split off the ending, like .jpg
    ext = os.path.splitext(file)[1].lower()

    # find which category this ending belongs to
    category = "Others"
    for name, endings in TYPES.items():
        if ext in endings:
            category = name
            break

    # make the category folder inside test (skip if it already exists)
    dest_folder = os.path.join(FOLDER, category)
    os.makedirs(dest_folder, exist_ok=True)

    # move the file into its category folder
    shutil.move(os.path.join(FOLDER, file), os.path.join(dest_folder, file))
    print(file, "->", category) 

    # skip folders — only sort actual files
    if not os.path.isfile(os.path.join(FOLDER, file)):
        continue