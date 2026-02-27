# 🎬 Universal Public Video Downloader  
(720p+ | Proxy / Tor / VPN Support)

A Python-based video downloader built using `yt-dlp` that can download videos from **YouTube and 1000+ public websites**, including social media platforms and streaming sites that provide publicly accessible content.

---

## 🚀 Features

- 🌍 Supports 1000+ public websites (not only YouTube)
- 📺 Lists available resolutions ≥ 720p
- 🎯 Manual resolution selection
- 🔐 Network routing modes:
  - Normal (Direct)
  - Custom Proxy
  - Tor (SOCKS5)
  - VPN (System-managed)
- 🔄 Resume interrupted downloads
- 🎵 Automatically merges best audio
- 💾 Saves downloads in `downloads/` directory
- 🧠 Smart format detection via `yt-dlp`

---

## 🌐 Supported Websites

This project uses `yt-dlp`, which supports downloading from many public platforms, including:

- YouTube
- Vimeo
- Dailymotion
- Twitter (X)
- Facebook (public videos)
- Instagram (public posts)
- Reddit
- Twitch (public VODs)
- And many more...

To see full supported site list:

```bash
yt-dlp --list-extractors
```

⚠️ Only publicly accessible videos are supported.

---

## 📦 Requirements

- Python 3.8+
- `yt-dlp`
- FFmpeg (required for merging video + audio)

---

## 🔧 Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/public-video-downloader.git
cd public-video-downloader
```

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
# or
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install yt-dlp
```

### 4️⃣ Install FFmpeg

Linux:
```bash
sudo apt install ffmpeg
```

Mac:
```bash
brew install ffmpeg
```

Windows:
Download from https://ffmpeg.org and add to PATH.

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

You will be prompted for:

1. Public video URL
2. Network Mode
3. Resolution selection

---

## 🌐 Network Modes Explained

### 1️⃣ Normal (No Proxy)
Uses direct internet connection.

### 2️⃣ Proxy
Provide proxy in format:

```
socks5://127.0.0.1:1080
http://user:pass@ip:port
```

### 3️⃣ Tor
Uses default Tor SOCKS5 proxy:

```
socks5://127.0.0.1:9050
```

Make sure Tor service is running:

```bash
sudo service tor start
```

### 4️⃣ VPN
Uses system-level VPN routing.

---

## 📁 Output

Downloads are saved inside:

```
downloads/
```

File format:

```
VideoTitle.mp4
```

---

## ⚙️ How It Works

1. Extract metadata using `yt-dlp`
2. Filter formats ≥ 720p
3. Remove duplicate resolutions
4. Let user choose format
5. Download selected video + best audio
6. Merge into MP4 using FFmpeg

---

## 🔁 Reliability Features

The downloader includes:

- `continuedl=True`
- `retries=10`
- `fragment_retries=10`

Ensures stable downloads even on slow or unstable networks.

---

## 🧠 Future Improvements

- Web UI (FastAPI + Tailwind)
- Download progress bar + ETA
- File size preview before download
- Onion share QR code for sharing
- Background job queue
- Download history tracking
- Docker deployment
- Tor hidden service support

---

## ⚠️ Legal Notice

This tool downloads **publicly accessible content only**.

Users are responsible for complying with:
- Website Terms of Service
- Copyright laws
- Local regulations

The author is not responsible for misuse.

---

## ❤️ Built With

- Python
- yt-dlp
- FFmpeg

---


## 🙏 Credits

This project is powered by the amazing open-source project:

**yt-dlp**  
GitHub: https://github.com/yt-dlp/yt-dlp  

`yt-dlp` is a feature-rich command-line audio/video downloader maintained by dedicated contributors.  
This project acts as a wrapper around `yt-dlp` and does not reimplement its core functionality.

Special thanks to all yt-dlp contributors for maintaining and improving the project.

---

## 📄 License Notice

This project depends on `yt-dlp`, which is licensed under the Unlicense.  
Please review their license before redistribution or commercial use.
