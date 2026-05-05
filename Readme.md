# 🎬 Bilibili Batch Downloader (Python GUI)

A simple and powerful Python GUI application to download multiple Bilibili videos sequentially with real-time progress tracking.

---

## 🚀 Features

* 📥 Download multiple Bilibili videos (batch mode)
* 📊 Live progress percentage for each video
* ⏳ Estimated time remaining (ETA)
* ✅ Tracks number of completed downloads
* 📂 One-click button to open download folder
* 🧠 Automatically fixes incomplete URLs (adds `https://`)
* 🔐 Uses browser cookies (Firefox) to bypass restrictions

---

## 🖥️ GUI Preview

* Paste multiple video links (one per line)
* Click **Start Download**
* Monitor:

  * Progress %
  * ETA
  * Completed videos

---

## 📦 Requirements

* Python 3.x
* Linux (tested on Kali Linux)
* yt-dlp
* Mozilla Firefox
* Tkinter (usually pre-installed)

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/SHANTOSH7/bilibili-downloader.git
cd bilibili-downloader
```

### 2. Create virtual environment

```bash
python3 -m venv bilibili-env
source bilibili-env/bin/activate
```

### 3. Install dependencies

```bash
pip install yt-dlp browser-cookie3
```

---

## ▶️ Usage

```bash
python bilibili_downloader.py
```

---

## ⚠️ Important Notes

* You **must be logged into Bilibili in Firefox** for downloads to work.
* This tool uses your browser cookies to bypass HTTP 412 errors.
* Only download content you have permission to access.

---

## 🛠️ How It Works

* Uses `yt-dlp` to fetch and download videos
* Extracts cookies from Firefox for authenticated access
* Runs downloads in a separate thread to keep GUI responsive
* Updates progress using yt-dlp hooks

---

## 📂 Output Location

Downloaded videos are saved in:

```
~/Downloads/bilibili_videos
```

---

## ❗ Troubleshooting

### 1. Module not found

```bash
pip install yt-dlp browser-cookie3
```

### 2. HTTP 412 Error

* Make sure you are logged into Bilibili in Firefox

### 3. Cookies not found

* Open Firefox once and close it:

```bash
firefox
```

---

## 💡 Future Improvements

* 🎨 Modern UI with progress bars
* ⚡ Parallel downloads
* 🔁 Auto retry failed downloads
* 🌙 Dark mode
* 📁 Custom download location selector

---

## 📜 License

This project is for educational purposes only.
Use responsibly and respect content ownership.

---

## 🤝 Contributing

Pull requests are welcome!
Feel free to improve UI, performance, or features.

---

## ⭐ Support

If you found this useful, consider giving it a ⭐ on GitHub!
