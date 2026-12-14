# BLM101 Dönem Projesi: Görsel Veri Temsili ve Piksel Sanatı (PPM Formatında Görsel Üretici)

## Öğrenci Bilgileri
* **Ad Soyad:** Kağan Denizli
* **Öğrenci Numarası:** 25360859066
* **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş
* **Kurum:** Bursa Teknik Üniversitesi, Bilgisayar Mühendisliği

---

## Proje Konusu
**2. Proje (2. Grup):** Görsel Veri Temsili ve Piksel Sanatı — *Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)*

Bu proje, harici bir görüntü işleme kütüphanesi kullanmadan, yalnızca Python'ın standart dosya yazma yetenekleriyle metin tabanlı **PPM (Portable Pixmap - P3)** formatında renkli piksel görselleri üretmek amacıyla geliştirilmiştir.

---

## Proje Klasör Yapısı

```text
BLM101_25360859066_KaganDenizli/
├── src/
│   ├── main.py          # Kullanıcı menüsü, girdi doğrulama ve program akışı
│   ├── desenler.py      # Desen algoritmaları ve 2 boyutlu RGB matris üretimi
│   └── ppm_yazici.py    # Piksel matrisini P3 formatında .ppm dosyasına yazma
├── ornekler/            # Program ile üretilen örnek .ppm çıktı dosyaları
├── sunum.pdf            # Konu anlatım sunumu
└── README.md            # Proje dokümantasyonu
```

---

## Kurulum ve Çalıştırma

### Gereksinimler
* **Python 3.8** veya üzeri (herhangi bir harici kütüphane kurulumu gerekmez; yalnızca standart `os` modülü kullanılır).

### Çalıştırma Adımları
1. Repoyu bilgisayarınıza indirin veya klonlayın:
   ```bash
   git clone [https://github.com/kagan-denizli/BLM101_25360859066_KaganDenizli.git](https://github.com/kagan-denizli/BLM101_25360859066_KaganDenizli.git)
   cd BLM101_25360859066_KaganDenizli
   ```
2. Ana programı çalıştırın:
   ```bash
   python src/main.py
   ```
3. Konsoldaki menüden üretmek istediğiniz deseni seçin; boyutları, RGB renk değerlerini (0-255) ve dosya adını girin.
4. Oluşturulan `.ppm` dosyası otomatik olarak `ornekler/` klasörüne kaydedilir.

*(Not: `.ppm` dosyalarını görüntülemek için GIMP, IrfanView, VS Code Netpbm/PBM-PPM-PGM Viewer eklentisi veya çevrim içi PPM görüntüleyiciler kullanılabilir.)*

---

## Proje ve Algoritma Açıklaması

### Kod Mimarisi ve Modüller
Proje, sorumlulukların ayrılması ilkesine göre üç bağımsız Python modülüne bölünmüştür:

| Modül | Fonksiyonlar | Görevi |
| :--- | :--- | :--- |
| `src/main.py` | `main()`, `menuyu_goster()`, `tam_sayi_al()`, `rgb_renk_al()`, `yon_al()` | Konsol arayüzünü yönetir, kullanıcıdan alınan boyut ve 0-255 RGB değerlerini doğrular ve ilgili desen fonksiyonunu çağırır. |
| `src/desenler.py` | `satranc_tahtasi_uret()`, `bayrak_cizgi_uret()`, `gradyan_uret()` | Seçilen desene göre her pikselin `(R, G, B)` değerini hesaplayarak 2 boyutlu bir piksel matrisi döndürür. |
| `src/ppm_yazici.py` | `ppm_kaydet()` | Üretilen 2 boyutlu matrisi alır, `P3` başlık bilgilerini ekleyerek `ornekler/` klasörüne `.ppm` dosyası olarak yazar. |

### PPM (P3) Dosya Yapısı
PPM'in `P3` türü tamamen düz metin (ASCII) tabanlıdır. Dosyanın ilk üç satırı başlık bilgilerini içerir, ardından piksellerin Kırmızı (R), Yeşil (G) ve Mavi (B) değerleri sırayla yazılır:

```text
P3
genislik yukseklik
255
R G B  R G B  ...
```

### Desen Algoritmalarının Mantığı
1. **Satranç Tahtası Deseni:** İç içe döngülerle gezilen her `(x, y)` pikselinin hangi kare bloğuna düştüğü tam sayı bölmesiyle (`x // kare_boyutu`, `y // kare_boyutu`) bulunur. Blok koordinatlarının toplamı çift ise 1. renk, tek ise 2. renk atanır.
2. **Renkli Bayrak / Çizgili Desen:** Seçilen yöne (yatay veya dikey) göre pikselin toplam boyut içindeki oranı renk sayısıyla çarpılır (`int((y / yukseklik) * serit_sayisi)`). Elde edilen indeks kullanılarak piksele ilgili şeridin RGB rengi verilir.
3. **İki Renk Arası Gradyan (Doğrusal Enterpolasyon):** Başlangıç ve bitiş renkleri arasında yumuşak geçiş sağlamak için her pikselde `0.0` ile `1.0` arasında bir ilerleme oranı hesaplanır (`t = x / (genislik - 1)`). R, G ve B kanallarının her biri `baslangic + (bitis - baslangic) * t` formülüyle hesaplanıp en yakın tam sayıya yuvarlanır.