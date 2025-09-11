import subprocess
import sys

# قائمة الحزم المطلوبة
packages = [
    "requests",
    "beautifulsoup4",
    "PyQt5",
    "Pillow",
    "piexif",
    "exifread",
    "pytesseract",
    "python-whois",
    "tabulate",
    "facebook-scraper",
    "instaloader",
    "aiohttp",
    "aiohttp-socks",
    "playwright"
]

def install(package):
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"[✓] {package} تم تثبيتها بنجاح.")
    except subprocess.CalledProcessError:
        print(f"[X] حدث خطأ أثناء تثبيت {package}.")

def main():
    print("جاري تثبيت جميع المكتبات المطلوبة...")
    for package in packages:
        install(package)
    print("\nتم تثبيت جميع المكتبات.")

if __name__ == "__main__":
    main()
