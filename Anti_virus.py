from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
import os
import stat
import time
#debut!!!!
DOWNLOAD_DIR = "/storage/emulated/0/Download"

class DownloadHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return

        try:
            # Attendre que le téléchargement soit terminé
            time.sleep(2)

            path = Path(event.src_path)

            # Renommer en .txt si nécessaire
            if path.suffix.lower() != ".txt":
                nouveau = path.with_suffix(".txt")

                if not nouveau.exists():
                    path.rename(nouveau)
                    path = nouveau

            # Lecture seule pour tout le monde
            os.chmod(
                path,
                stat.S_IRUSR |
                stat.S_IRGRP |
                stat.S_IROTH
            )

            print(f"Protégé : {path}")

        except Exception as e:
            print(f"Erreur : {e}")

observer = Observer()
observer.schedule(
    DownloadHandler(),
    path=DOWNLOAD_DIR,
    recursive=False
)

observer.start()

print("Surveillance active...")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()
