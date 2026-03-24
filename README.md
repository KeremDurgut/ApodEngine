# APOD Wallpaper Engine

Astronomy Picture of the Day (APOD) Wallpaper Engine, NASA'nın sunduğu günlük uzay görsellerini bilgisayarınızın masaüstü arka planı olarak ayarlayan, Windows işletim sistemi için yazılmış otomatik bir scripttir. Cihazınızı her gün yeni bir uzay macerasına ve manzarasına açmanız için tasarlanmıştır.

## Kurulum ve Yapılandırma

Bu script Windows ortamında çalışmak üzere (özellikle `ctypes.windll` fonksiyonlarını kullanarak) oluşturulmuştur.


   **API Anahtarı Alın ve Ayarlayın**
   * [api.nasa.gov](https://api.nasa.gov/) adresinden kendinize ait ücretsiz bir NASA API anahtarı alın.
   * Proje klasörünüzde `.env.example` dosyasının adını `.env` olarak değiştirin ve içine anahtarınızı ekleyin:
     ```env
     NASA_API_KEY=kendi_api_anahtariniz
     ```
   * (Eğer API anahtarı eklemezseniz uygulama, oran sınırları olan varsayılan "DEMO_KEY" ile de çalışmayı dener.)

## Windows Görev Zamanlayıcı (Task Scheduler) ile Otomatikleştirme

Scriptin her gün bilgisayarınızı açtığınızda veya belirlediğiniz bir saatte arkaplanı otomatik değiştirmesi için Görev Zamanlayıcı'ya ayarlayabilirsiniz:

1. Başlat menüsünü açın ve **Görev Zamanlayıcısı (Task Scheduler)** yazarak uygulamayı başlatın.
2. Sağdaki Eylemler panelinden **Temel Görev Oluştur... (Create Basic Task...)** seçeneğine tıklayın.
3. Göreve bir isim verin (örn. "APOD Wallpaper Güncelleyici") ve "İleri"ye tıklayın.
4. "Oturum açtığımda (When I log on)" veya "Günlük (Daily)" seçeneğini işaretleyin. İleri deyin.
5. "Program başlat (Start a program)" seçeneğini işaretleyip tekrar İleri deyin.
6. **Program/Script kısmına**: `python` yazın (Eğer Python yolunuz ortam değişkenlerinde kayıtlı değilse tam yolu girin, örn: `C:\Python310\python.exe` ya da `pythonw.exe` siyah pencere çıkmaması için).
7. **Argümanlar (Add arguments) kısmına**: `main.py` dosyasının tam yolunu girin. Örneğin: `"C:\Kullanicilar\Adiniz\Projeler\APODWallpaperEngine\main.py"` (dosya yolunda boşluk varsa tırnak içine almayı unutmayın).
8. **Başlama Yeri (Start in) kısmına**: Projenizin klasör yolunu girin. Örneğin: `C:\Kullanicilar\Adiniz\Projeler\APODWallpaperEngine\` (tırnaksız).
9. "İleri" ve sonrasında "Son" tuşuna basarak işlemi tamamlayın.

Artık script, belirlediğiniz tetikleyiciye göre Windows tarafından otomatik olarak arka planda çalıştırılacak ve resimlerinizi tazeleyecektir.
