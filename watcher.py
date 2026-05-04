from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
from organizer import organize_folder


class WatchHandler(FileSystemEventHandler):
    def __init__(self, path):
        self.path = path

    def on_created(self, event):
        if not event.is_directory:
            print("New file detected...")
            organize_folder(self.path)


def watch_folder(path):
    event_handler = WatchHandler(path)
    observer = Observer()

    observer.schedule(event_handler, path, recursive=False)
    observer.start()

    print("Watching folder... Press Ctrl+C to stop")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()