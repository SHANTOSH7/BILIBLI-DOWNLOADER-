import tkinter as tk
from tkinter import messagebox, scrolledtext
import threading
import yt_dlp
import os
import subprocess

class DownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bilibili Batch Downloader")
        self.root.geometry("650x520")

        self.download_path = os.path.expanduser("~/Downloads/bilibili_videos")
        os.makedirs(self.download_path, exist_ok=True)

        self.total_videos = 0
        self.completed_videos = 0

        # UI
        tk.Label(root, text="Enter Bilibili Links (one per line):").pack()

        self.text_area = scrolledtext.ScrolledText(root, height=10)
        self.text_area.pack(fill="both", padx=10, pady=10)

        self.progress_label = tk.Label(root, text="Progress: 0%")
        self.progress_label.pack()

        self.eta_label = tk.Label(root, text="ETA: --")
        self.eta_label.pack()

        self.status_label = tk.Label(root, text="Status: Idle")
        self.status_label.pack()

        self.count_label = tk.Label(root, text="Completed: 0/0")
        self.count_label.pack()

        tk.Button(root, text="Start Download", command=self.start_download).pack(pady=5)
        tk.Button(root, text="Open Download Folder", command=self.open_folder).pack(pady=5)

    def open_folder(self):
        subprocess.Popen(["xdg-open", self.download_path])

    def fix_url(self, url):
        url = url.strip()
        if not url.startswith("http"):
            return "https://" + url
        return url

    def start_download(self):
        links = self.text_area.get("1.0", tk.END).strip().split("\n")
        links = [self.fix_url(link) for link in links if link.strip()]

        if not links:
            messagebox.showerror("Error", "Please enter at least one link")
            return

        self.total_videos = len(links)
        self.completed_videos = 0

        threading.Thread(target=self.download_videos, args=(links,), daemon=True).start()

    def download_videos(self, links):
        for index, url in enumerate(links):
            self.status_label.config(text=f"Downloading video {index+1}/{self.total_videos}")

            def hook(d):
                if d['status'] == 'downloading':
                    percent = d.get('_percent_str', '0%')
                    eta = d.get('eta', 0)

                    self.progress_label.config(text=f"Progress: {percent}")
                    self.eta_label.config(text=f"ETA: {eta}s")

                elif d['status'] == 'finished':
                    self.completed_videos += 1
                    self.count_label.config(
                        text=f"Completed: {self.completed_videos}/{self.total_videos}"
                    )

            ydl_opts = {
                'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
                'progress_hooks': [hook],
                'quiet': True,

                # ✅ FIX: use Firefox cookies
                'cookiesfrombrowser': ('firefox',),
            }

            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([url])
            except Exception as e:
                print(f"Error downloading {url}: {e}")

        self.status_label.config(text="All downloads completed!")

# Run
if __name__ == "__main__":
    root = tk.Tk()
    app = DownloaderApp(root)
    root.mainloop()
