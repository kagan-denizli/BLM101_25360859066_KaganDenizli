import os

# Bu modül, 2 boyutlu RGB piksel matrisini P3 formatında .ppm dosyasına kaydeder.
def ppm_kaydet(dosya_adi, genislik, yukseklik, piksel_matrisi):
    # Kullanıcı uzantı yazmayı unutursa dosya adının sonuna .ppm ekler
    if not dosya_adi.endswith(".ppm"):
        dosya_adi += ".ppm"

    # Bu dosyanın bulunduğu src klasöründen bir üstteki ana proje klasörüne çıkar
    ana_klasor = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cikti_klasoru = os.path.join(ana_klasor, "ornekler")

    # ornekler klasörü yoksa otomatik oluşturur, zaten varsa hata vermez
    os.makedirs(cikti_klasoru, exist_ok=True)
    tam_yol = os.path.join(cikti_klasoru, dosya_adi)

    # Dosyayı yazma ("w") modunda açar; with bloğu bitince dosyayı güvenle kapatır
    with open(tam_yol, "w", encoding="utf-8") as dosya:
        # PPM başlık (header) satırlarını yazar
        dosya.write("P3\n")
        dosya.write(f"{genislik} {yukseklik}\n")
        dosya.write("255\n")

        # Matristeki her satırı ve o satırdaki her (R, G, B) pikselini dolaşır
        for satir in piksel_matrisi:
            satir_metni = []
            for r, g, b in satir:
                satir_metni.append(f"{r} {g} {b}")
            # Satırdaki tüm pikselleri boşlukla birleştirip alt satıra geçer
            dosya.write(" ".join(satir_metni) + "\n")

    return tam_yol


# Dosya doğrudan çalıştırıldığında fonksiyonu test etmek için küçük bir deneme
if __name__ == "__main__":
    test_matrisi = [
        [(255, 0, 0), (0, 255, 0)],
        [(0, 0, 255), (255, 255, 255)]
    ]
    olusan_dosya = ppm_kaydet("test_gorsel.ppm", 2, 2, test_matrisi)
    print(f"Görsel başarıyla oluşturuldu: {olusan_dosya}")