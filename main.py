import requests
import os
import ctypes
from datetime import date, timedelta

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# --- Yapılandırma ---
# Kendi API anahtarınızı https://api.nasa.gov/ adresinden alabilirsiniz.
# Proje klasöründe bir .env dosyası oluşturup NASA_API_KEY=xxx şeklinde tanımlayabilirsiniz.
API_KEY = os.environ.get("NASA_API_KEY", "DEMO_KEY")
# Resimlerin kaydedileceği klasör.
SAVE_DIR = os.path.join(os.path.expanduser("~"), "APOD_Resimleri")

# --- Sabitler ---
APOD_URL = "https://api.nasa.gov/planetary/apod"
SPI_SETDESKWALLPAPER = 20


def get_apod_data():
    """NASA APOD API'sinden bugünün verilerini çeker."""
    try:
        response = requests.get(APOD_URL, params={"api_key": API_KEY}, timeout=15)
        response.raise_for_status()  # Hata oluşursa istisna fırlat
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"API isteği başarısız oldu: {e}")
        return None


def download_image(image_url, title):
    """Verilen URL'den resmi indirir ve dosya yolunu döndürür."""
    if not os.path.exists(SAVE_DIR):
        os.makedirs(SAVE_DIR)

    # Geçersiz karakterleri dosya adından temizle
    safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '_')).rstrip()
    if not safe_title:
        safe_title = "apod_image"
        
    # Uzantıyı belirle (genelde jpg)
    ext = ".jpg"
    if image_url.lower().endswith(".png"):
        ext = ".png"
        
    filename = f"{safe_title}{ext}"
    filepath = os.path.join(SAVE_DIR, filename)

    try:
        print(f"Resim indiriliyor: {image_url}")
        response = requests.get(image_url, timeout=30)
        response.raise_for_status()
        
        with open(filepath, 'wb') as handler:
            handler.write(response.content)

        return filepath
    except requests.exceptions.RequestException as e:
        print(f"Resim indirme başarısız oldu: {e}")
        return None
    except Exception as e:
        print(f"Dosya işleme hatası: {e}")
        return None


def set_wallpaper(image_path):
    """Windows arka planını ayarlar."""
    if not image_path:
        return

    print(f"Arka plan ayarlanıyor: {image_path}")
    # ctypes.windll.user32.SystemParametersInfoW(Aksiyon, 0, DosyaYolu, Bayraklar)
    # 0 = Başarılı, 1 = Başarısız
    if ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, image_path, 3):
        print("Arka plan başarıyla ayarlandı.")
    else:
        print("Arka plan ayarlama başarısız oldu.")


def main():
    """Ana işlevi çalıştırır."""
    print("NASA APOD duvar kağıdı güncellemesi başlatıldı...")

    # 1. Klasörün var olduğundan emin ol.
    if not os.path.exists(SAVE_DIR):
        os.makedirs(SAVE_DIR)
        print(f"Kaydetme dizini oluşturuldu: {SAVE_DIR}")

    # 2. Günün APOD verisini al.
    apod_data = get_apod_data()

    if not apod_data or 'url' not in apod_data:
        print("APOD verisi alınamadı veya geçerli bir resim URL'si yok.")
        return

    # 3. Resim yerine Video/iFrame varsa atla.
    if apod_data.get('media_type') != 'image':
        print(f"Bugünün medyası resim değil ({apod_data.get('media_type')}). Atlanıyor.")
        return

    # 4. Resmi indir ve kaydet.
    image_url = apod_data.get('hdurl', apod_data['url'])  # HD varsa HD'yi tercih et
    title = apod_data.get('title', 'apod_image')

    print(f"Başlık: {title}")

    image_path = download_image(image_url, title)

    if image_path:
        # 5. Arka planı ayarla.
        set_wallpaper(image_path)
    else:
        print("Resim yolu bulunamadı, arka plan ayarlanamadı.")


if __name__ == "__main__":
    main()
