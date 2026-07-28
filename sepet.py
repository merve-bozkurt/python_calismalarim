urunler = {"elma": 45, "ekmek": 15, "süt": 25, "peynir": 360, "pirinç":95}
sepet = []

while True:
    print("\nÜrünler:", urunler)
    secim = input("Sepete eklemek istediğiniz ürün (Bitirmek için 'tamam'): ").lower()
    
    if secim == "tamam":
        break
    
    if secim in urunler:
        sepet.append(secim)
        print(f"{secim} sepete eklendi.")
    else:
        print("Bu ürün markette yok!")

# FİŞ YAZDIRMA DÖNGÜSÜ
print("\n" + "="*20)
print("     ALİŞVERİŞ FİŞİ     ")
print("="*20)

toplam = 0
# Sepetteki her benzersiz ürünü döngüyle sayıyoruz
yazdirilanlar = []
for urun in sepet:
    if urun not in yazdirilanlar:
        adet = sepet.count(urun)
        fiyat = urunler[urun] * adet
        toplam += fiyat
        print(f"{urun.capitalize()}: {adet} Adet x {urunler[urun]} TL = {fiyat} TL")
        yazdirilanlar.append(urun)

print("-" * 20)
print(f"GENEL TOPLAM: {toplam} TL")
print("="*20)