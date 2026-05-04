import os
import shutil
from datetime import datetime

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Videos": [".mp4", ".mkv"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Code": [".py", ".js", ".html"]
}


def log(message):
    with open("logs.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {message}\n")


def get_unique_path(path):
    base, ext = os.path.splitext(path)
    counter = 1

    while os.path.exists(path):
        path = f"{base}_({counter}){ext}"
        counter += 1

    return path


def organize_folder(path):
    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):
            moved = False

            for folder, extensions in FILE_TYPES.items():
                if any(file.lower().endswith(ext) for ext in extensions):

                    target_folder = os.path.join(path, folder)
                    os.makedirs(target_folder, exist_ok=True)

                    new_path = os.path.join(target_folder, file)
                    new_path = get_unique_path(new_path)

                    shutil.move(file_path, new_path)

                    print(f"Moved {file} -> {folder}")
                    log(f"Moved {file} -> {folder}")

                    moved = True
                    break

            if not moved:
                other_folder = os.path.join(path, "Others")
                os.makedirs(other_folder, exist_ok=True)

                new_path = os.path.join(other_folder, file)
                new_path = get_unique_path(new_path)

                shutil.move(file_path, new_path)

                print(f"Moved {file} -> Others")
                log(f"Moved {file} -> Others")