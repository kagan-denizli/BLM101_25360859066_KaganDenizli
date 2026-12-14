# Bu modül, kullanıcı arayüzünü (konsol menüsü), girdi doğrulamasını ve
# diğer modüller arasındaki akışı yönetir.

from desenler import satranc_tahtasi_uret, bayrak_cizgi_uret, gradyan_uret
from ppm_yazici import ppm_kaydet


def tam_sayi_al(mesaj, min_deger=1, max_deger=None):
    # Kullanıcıdan belirtilen aralıkta geçerli bir tam sayı alana kadar tekrar sorar
    while True:
        try:
            deger = int(input(mesaj))
            if deger < min_deger:
                print(f"Hata: Değer en az {min_deger} olmalıdır.")
            elif max_deger is not None and deger > max_deger:
                print(f"Hata: Değer en fazla {max_deger} olmalıdır.")
            else:
                return deger
        except ValueError:
            print("Hata: Lütfen sadece tam sayı giriniz.")


def rgb_renk_al(renk_etiketi):
    # Kullanıcıdan 0-255 aralığında Kırmızı, Yeşil ve Mavi değerlerini alır
    print(f"\n--- {renk_etiketi} için RGB değerleri (0-255) ---")
    r = tam_sayi_al("  Kırmızı (R): ", 0, 255)
    g = tam_sayi_al("  Yeşil   (G): ", 0, 255)
    b = tam_sayi_al("  Mavi    (B): ", 0, 255)
    return (r, g, b)


def yon_al():
    # Çizgi veya gradyan yönünü kullanıcıdan seçtirir
    print("\nDesen yönünü seçiniz:")
    print("  1 - Yatay")
    print("  2 - Dikey")
    secim = tam_sayi_al("Seçiminiz (1 veya 2): ", 1, 2)
    return "yatay" if secim == 1 else "dikey"


def menuyu_goster():
    # Ana menü seçeneklerini ekrana yazdırır
    print("\n==========================================")
    print("   PPM FORMATINDA PİKSEL SANATI ÜRETİCİ   ")
    print("==========================================")
    print("1 - Satranç Tahtası Deseni")
    print("2 - Renkli Bayrak / Çizgili Desen")
    print("3 - İki Renk Arası Gradyan (Geçiş)")
    print("0 - Çıkış")


def main():
    # Kullanıcı çıkış yapana kadar programı döngüde tutar
    while True:
        menuyu_goster()
        secim = tam_sayi_al("Bir seçenek giriniz (0-3): ", 0, 3)

        if secim == 0:
            print("Programdan çıkılıyor...")
            break

        # Tüm desenler için ortak olan görsel boyutlarını alır
        print("\n--- Görsel Boyutları (Piksel) ---")
        genislik = tam_sayi_al("Genişlik (örn: 100): ", 1)
        yukseklik = tam_sayi_al("Yükseklik (örn: 100): ", 1)

        if secim == 1:
            renk1 = rgb_renk_al("1. Kare Rengi")
            renk2 = rgb_renk_al("2. Kare Rengi")
            kare_boyutu = tam_sayi_al("\nHer bir karenin piksel boyutu (örn: 20): ", 1)
            matris = satranc_tahtasi_uret(genislik, yukseklik, renk1, renk2, kare_boyutu)
            varsayilan_ad = "satranc_tahtasi.ppm"

        elif secim == 2:
            serit_sayisi = tam_sayi_al("\nKaç renk şeridi olsun? (örn: 3): ", 2)
            renk_listesi = []
            for i in range(1, serit_sayisi + 1):
                renk_listesi.append(rgb_renk_al(f"{i}. Şerit Rengi"))
            yon = yon_al()
            matris = bayrak_cizgi_uret(genislik, yukseklik, renk_listesi, yon)
            varsayilan_ad = "bayrak_desen.ppm"

        elif secim == 3:
            baslangic_renk = rgb_renk_al("Başlangıç Rengi")
            bitis_renk = rgb_renk_al("Bitiş Rengi")
            yon = yon_al()
            matris = gradyan_uret(genislik, yukseklik, baslangic_renk, bitis_renk, yon)
            varsayilan_ad = "gradyan_desen.ppm"

        # Kullanıcı dosya adı girmezse varsayılan adı kullanır
        dosya_adi = input(f"\nKaydedilecek dosya adı (boş bırakılırsa '{varsayilan_ad}'): ").strip()
        if not dosya_adi:
            dosya_adi = varsayilan_ad

        kayit_yolu = ppm_kaydet(dosya_adi, genislik, yukseklik, matris)
        print(f"\nGörsel başarıyla oluşturuldu: {kayit_yolu}")


if __name__ == "__main__":
    main()