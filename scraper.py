import os
import re
import urllib.parse
from bs4 import BeautifulSoup
import requests
MAX_NEW_SONGS_PER_RUN = 100

# لیست سایت‌ها بعد از حذف تکراری‌ها و پالایش لینک‌های نامرتبط
TARGET_SITES = [
    "https://musicbaran1.ir/",
    "https://aparatmusic.com/",
    "https://musictarin.com/",
    "https://bir-music.com/",
    "https://bir-music.com/category/music/",
    "https://www.teh-music.com/",
    "https://www.teh-music.com/music/",
    "https://biamusic.ir/",
    "https://biamusic.ir/category/music/",
    "https://musicdel.ir/",
    "https://musicdel.ir/single-tracks/page/2/",
    "https://download1music.ir/category/top-songs/",
    "https://download1music.ir/category/",
    "https://download1music.ir/",
    "https://mojekooh.com/",
    "https://nex1music.com/",
    "https://uptune.ir/music/",
    "https://musics-fa.com/",
    "https://musics-fa.com/vip-music/",
    "https://nicmusic.net/",
    "https://mahanmusic.net/new-music/",
    "https://mahanmusic.net/top-songs/",
    "https://sakhamusic.ir/",
    "https://dibasmusic.com/",
    "https://behmelody.in/",
    "https://melodya.ir/",
    "https://sevilmusics.com/topic/ghadimi/",
    "https://melody98.ir/music/",
    "https://niyazmusic.ir/",
    "https://musics-mehr.com/",
    "https://ir-music.ir/",
    "https://musighi.com/",
    "https://upmusics.com/",
    "https://next1.ir/",
    "https://mytehranmusic.com/",
    "https://musicsweb.ir/download-music/",
    "https://artmusics.top/",
    "https://musicmine.ir/",
    "https://birseda.net/",
    "https://avapedia.com/music/",
    "https://taktaraneh.com/",
    "https://www.teh-dl.ir/",
    "https://mokhtalefmusic.com/category/",
    "https://mokhtalefmusic.com/",
    "https://www.irmp3.ir/",
    "https://iranmusic.ir/",
    "https://www.mybia2music.com/",
    "https://rozmusic.com/",
    "https://pop-music.ir/",
    "https://www.jenab-music.com/",
]

DOWNLOAD_DIR = "downloads"
HISTORY_FILE = "downloaded.txt"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
}


def load_history():
    """خواندن کلیدهای ترانه‌های دانلود شده پیشین"""
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return set(line.strip() for line in f if line.strip())
    return set()


def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        for item in sorted(history):
            f.write(f"{item}\n")


def get_normalized_key(url_or_filename):
    """
    حذف نشانه‌های کیفیت (320, 128, 64) و تمیز کردن نام برای تشخیص یکتایی ترانه
    مثال:
      Song_Name_128.mp3  -> songname
      Song_Name (320).mp3 -> songname
    """
    raw_name = url_or_filename.split("/")[-1].split("?")[0]
    decoded = urllib.parse.unquote(raw_name).lower()
    decoded = re.sub(r"\.mp3$", "", decoded, flags=re.IGNORECASE)

    # حذف تمام الگوهای کیفی رایج: (320), [320], _320, -320, 128kbps و ...
    clean_name = re.sub(
        r"[-_ ]*(\(|\[)?(64|128|192|256|320)(kbps)?(\)|\])?",
        "",
        decoded,
        flags=re.IGNORECASE,
    )
    # حذف فاصله‌ها و کاراکترهای خاص برای مقایسه دقیق
    canonical_key = re.sub(r"[^a-z0-9\u0600-\u06FF]", "", clean_name)
    return canonical_key, clean_name.strip()


def extract_quality_rank(url):
    """تشخیص رتبه کیفیت فایل: ۳۲۰ > ۱۲۸ > ۶۴ > نامشخص"""
    url_lower = url.lower()
    if "320" in url_lower:
        return 320
    if "128" in url_lower:
        return 128
    if "64" in url_lower:
        return 64
    return 100


def clean_disk_filename(raw_name):
    decoded = urllib.parse.unquote(raw_name)
    sanitized = re.sub(r'[\\/*?:"<>|]', "", decoded).strip()
    return sanitized if sanitized.endswith(".mp3") else f"{sanitized}.mp3"


def scrape_site(site_url):
    """خزش و کشف لینک‌های مستقیم MP3 از یک صفحه"""
    print(f"[*] Crawling: {site_url}")
    mp3_links = set()
    try:
        response = requests.get(site_url, headers=HEADERS, timeout=15)
        if response.status_code != 200:
            return mp3_links

        soup = BeautifulSoup(response.text, "html.parser")

        # پیدا کردن لینک‌های داخل تگ <a>
        for a_tag in soup.find_all("a", href=True):
            href = a_tag["href"].strip()
            if ".mp3" in href.lower():
                full_url = urllib.parse.urljoin(site_url, href)
                mp3_links.add(full_url)

        # پیدا کردن لینک‌های داخل پلیرها
        for audio in soup.find_all(["audio", "source"]):
            src = audio.get("src", "").strip()
            if ".mp3" in src.lower():
                full_url = urllib.parse.urljoin(site_url, src)
                mp3_links.add(full_url)

    except Exception as ex:
        print(f"[!] Error reading {site_url}: {ex}")

    return mp3_links


def download_file(url, target_path):
    try:
        with requests.get(
            url, headers=HEADERS, stream=True, timeout=40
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

    # یک آهنگ برای هر کلید نرمال‌شده؛ نسخه با کیفیت بالاتر نگه داشته می‌شود.
    discovered_songs = {}

    print(f"[*] Starting crawl on {len(TARGET_SITES)} target pages...")

    for site in TARGET_SITES:
        for link in scrape_site(site):
            key, _ = get_normalized_key(link)

            if not key or key in history:
                continue

            quality = extract_quality_rank(link)
            current = discovered_songs.get(key)

            if current is None or quality > current[0]:
                discovered_songs[key] = (quality, link)

    # ترتیب ثابت باعث می‌شود اجرای مجدد نتایج قابل پیش‌بینی‌تری داشته باشد.
    selected_songs = sorted(
        discovered_songs.items(),
        key=lambda item: item[0]
    )[:MAX_NEW_SONGS_PER_RUN]

    print(
        f"[*] Found {len(discovered_songs)} unique new songs; "
        f"selected {len(selected_songs)} (limit: {MAX_NEW_SONGS_PER_RUN})."
    )

    successful_downloads = 0

    for key, (_, best_url) in selected_songs:
        raw_name = urllib.parse.unquote(
            best_url.split("/")[-1].split("?")[0]
        )
        filename = clean_disk_filename(raw_name)
        target_path = os.path.join(DOWNLOAD_DIR, filename)

        # جلوگیری از بازنویسی فایل موجود با نام یکسان
        if os.path.exists(target_path):
            print(f"[=] Already exists, skipping: {filename}")
            history.add(key)
            continue

        print(f"[+] Downloading: {filename}")

        if download_file(best_url, target_path):
            history.add(key)
            successful_downloads += 1

    save_history(history)

    print(
        f"[*] Finished. Successfully downloaded "
        f"{successful_downloads} new songs."
    )


if __name__ == "__main__":
    main()
