import os
import re
import urllib.parse
from bs4 import BeautifulSoup
import requests

TARGET_SITES = [
    "https://musicdel.ir/",
    "https://rozmusic.com/",
    "https://musics-fa.com/",
    "https://pop-music.ir/",
    "https://www.jenab-music.com/",
]

DOWNLOAD_DIR = "downloads"
HISTORY_FILE = "downloaded.txt"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}


def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return set(line.strip() for line in f if line.strip())
    return set()


def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        for url in sorted(history):
            f.write(f"{url}\n")


def clean_filename(url):
    raw_name = url.split("/")[-1].split("?")[0]
    decoded_name = urllib.parse.unquote(raw_name)
    sanitized = re.sub(r'[\\/*?:"<>|]', "", decoded_name)
    return sanitized if sanitized.endswith(".mp3") else f"{sanitized}.mp3"


def extract_mp3_links(site_url):
    print(f"[*] Crawling: {site_url}")
    mp3_links = set()
    try:
        response = requests.get(site_url, headers=HEADERS, timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # جستجوی تمام تگ‌های <a> با انتهای .mp3
        for a_tag in soup.find_all("a", href=True):
            href = a_tag["href"]
            if href.lower().endswith(".mp3"):
                full_url = urllib.parse.urljoin(site_url, href)
                mp3_links.add(full_url)

        # جستجوی تگ‌های صوتی احتمالی
        for audio in soup.find_all(["audio", "source"]):
            src = audio.get("src")
            if src and src.lower().endswith(".mp3"):
                full_url = urllib.parse.urljoin(site_url, src)
                mp3_links.add(full_url)

    except Exception as ex:
        print(f"[!] Error reading {site_url}: {ex}")

    return mp3_links


def download_file(url, target_path):
    try:
        with requests.get(
            url, headers=HEADERS, stream=True, timeout=60
        ) as response:
            response.raise_for_status()
            with open(target_path, "wb") as f:
                for chunk in response.iter_content(chunk_size=1024 * 64):
                    if chunk:
                        f.write(chunk)
        return True
    except Exception as ex:
        print(f"[!] Failed to download {url}: {ex}")
        if os.path.exists(target_path):
            os.remove(target_path)
        return False


def main():
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    history = load_history()

    all_links = set()
    for site in TARGET_SITES:
        links = extract_mp3_links(site)
        all_links.update(links)

    print(f"[*] Total unique MP3 links found: {len(all_links)}")

    new_downloads = 0
    for link in all_links:
        if link in history:
            continue

        filename = clean_filename(link)
        file_path = os.path.join(DOWNLOAD_DIR, filename)

        print(f"[+] Downloading: {filename}")
        if download_file(link, file_path):
            history.add(link)
            new_downloads += 1

    save_history(history)
    print(f"[*] Finished. Total new files downloaded: {new_downloads}")


if __name__ == "__main__":
    main()
