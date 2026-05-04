# Smart File Organizer

A Python automation tool that organizes files into folders based on type and can automatically watch a folder for new files.

## Features
- Organizes files into categories (Images, Videos, Documents, Code, Others)
- Auto mode: watches folder and organizes in real-time
- One-time mode: organize manually
- Logging support

## Tech Used
- Python
- OS module
- shutil
- watchdog

## How to Run

### Install dependencies
pip install watchdog

### Run app
python app.py

## Modes
1 → One-time organization  
2 → Auto mode (real-time monitoring)

## Example
Before:
test.jpg, file.pdf

After:
Images/test.jpg  
Documents/file.pdf

## Author
Krishna Patil
