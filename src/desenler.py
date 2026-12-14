# Bu modül, istenen boyut ve renklere göre 2 boyutlu RGB piksel matrisleri üretir.


def satranc_tahtasi_uret(genislik, yukseklik, renk1, renk2, kare_boyutu=1):
    # İki renkli satranç tahtası deseni oluşturur
    matris = []
    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            # Pikselin hangi kare bloğuna düştüğünü tam sayı bölmesiyle bulur
            kare_x = x // kare_boyutu
            kare_y = y // kare_boyutu

            # Blok koordinatlarının toplamı çiftse renk1, tekse renk2 seçilir
            if (kare_x + kare_y) % 2 == 0:
                satir.append(renk1)
            else:
                satir.append(renk2)
        matris.append(satir)
    return matris


def bayrak_cizgi_uret(genislik, yukseklik, renk_listesi, yon="yatay"):
    # Verilen renk listesini yatay veya dikey şeritler halinde yerleştirir
    matris = []
    serit_sayisi = len(renk_listesi)

    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            # Seçilen yöne göre pikselin hangi şeride (renk indeksine) düştüğünü hesaplar
            if yon == "yatay":
                indeks = int((y / yukseklik) * serit_sayisi)
            else:
                indeks = int((x / genislik) * serit_sayisi)

            # Ondalık taşma ihtimaline karşı indeksin liste sınırını aşmasını önler
            if indeks >= serit_sayisi:
                indeks = serit_sayisi - 1

            satir.append(renk_listesi[indeks])
        matris.append(satir)
    return matris


def gradyan_uret(genislik, yukseklik, baslangic_renk, bitis_renk, yon="yatay"):
    # İki RGB rengi arasında doğrusal geçiş (enterpolasyon) oluşturur
    matris = []
    r1, g1, b1 = baslangic_renk
    r2, g2, b2 = bitis_renk

    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            # 0.0 ile 1.0 arasında ilerleme oranını (t) hesaplar
            if yon == "yatay":
                t = x / (genislik - 1) if genislik > 1 else 0
            else:
                t = y / (yukseklik - 1) if yukseklik > 1 else 0

            # Her renk kanalı için ara değeri hesaplayıp tam sayıya yuvarlar
            r = round(r1 + (r2 - r1) * t)
            g = round(g1 + (g2 - g1) * t)
            b = round(b1 + (b2 - b1) * t)

            satir.append((r, g, b))
        matris.append(satir)
    return matris


# Modülü tek başına test etmek için 3 örnek görsel üretir
if __name__ == "__main__":
    from ppm_yazici import ppm_kaydet

    # 1. Test: 100x100 boyutunda, 20 piksellik karelerden oluşan siyah-beyaz satranç tahtası
    satranc = satranc_tahtasi_uret(100, 100, (0, 0, 0), (255, 255, 255), kare_boyutu=20)
    print("Oluşturuldu:", ppm_kaydet("test_satranc.ppm", 100, 100, satranc))

    # 2. Test: 150x90 boyutunda 3 yatay şeritli bayrak (Örn: Almanya bayrağı renkleri)
    bayrak_renkleri = [(0, 0, 0), (221, 0, 0), (255, 206, 0)]
    bayrak = bayrak_cizgi_uret(150, 90, bayrak_renkleri, yon="yatay")
    print("Oluşturuldu:", ppm_kaydet("test_bayrak.ppm", 150, 90, bayrak))

    # 3. Test: 150x100 boyutunda maviden sarıya yatay gradyan
    gradyan = gradyan_uret(150, 100, (0, 100, 255), (255, 220, 0), yon="yatay")
    print("Oluşturuldu:", ppm_kaydet("test_gradyan.ppm", 150, 100, gradyan))