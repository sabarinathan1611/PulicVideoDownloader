import yt_dlp
import os

def get_available_resolutions(url, proxy=None):
    ydl_opts = {
        "quiet": True,
        "proxy": proxy,
    }

    formats = []

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        for f in info.get("formats", []):
            height = f.get("height")
            if height and height >= 720:
                formats.append({
                    "format_id": f["format_id"],
                    "resolution": f"{height}p",
                    "ext": f.get("ext", "mp4")
                })

    # Remove duplicate resolutions
    unique = {item["resolution"]: item for item in formats}
    return list(unique.values())

def show_resolution_menu(resolutions):
    print("\nAvailable Resolutions:")
    for i, r in enumerate(resolutions, 1):
        print(f"{i}. {r['resolution']} ({r['ext']})")

    choice = int(input("\nSelect resolution number: "))
    return resolutions[choice - 1]["format_id"]

def download_selected_resolution(url, format_id, proxy=None, output_dir="downloads"):
    os.makedirs(output_dir, exist_ok=True)

    ydl_opts = {
        "format": f"{format_id}+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
        "continuedl": True,
        "retries": 10,
        "fragment_retries": 10,
        "proxy": proxy,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def select_network_mode():
    print("\nNetwork Mode:")
    print("1. Normal (No Proxy)")
    print("2. Proxy")
    print("3. Tor")
    print("4. VPN (System Managed)")

    mode = int(input("Enter choice : "))

    if mode == 1:
        return None  # Direct internet
    
    if mode == 2:
        proxy = input("Enter proxy (example: socks5://127.0.0.1:1080): ")
        return proxy
    
    if mode == 3:
        print("Using Tor SOCKS5: 127.0.0.1:9050")
        return "socks5://127.0.0.1:9050"
    
    if mode == 4:
        print("Using VPN (system controlled).")
        return None  # VPN handles routing externally

    return None

if __name__ == "__main__":
    video_url = input("Enter URL: ")

    proxy = select_network_mode()

    print("\nFetching available resolutions...")
    resolutions = get_available_resolutions(video_url, proxy)

    if not resolutions:
        print("No resolutions available above 720p.")
    else:
        format_id = show_resolution_menu(resolutions)
        print("\nDownloading...")
        download_selected_resolution(video_url, format_id, proxy)
        print("\nDownload completed successfully.")