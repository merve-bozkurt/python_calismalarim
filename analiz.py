metin= input("Lütfen analiz edilecek bir metin giriniz:\n")

sesli_harfler= "aeıiüuoöAEİIOUÜU"
sesli_sayisi= 0
harf_frekansi= {}

#Karakter karakter döngü
for karakter in metin:
    #sadece harfse işlem yap
    if karakter.isalpha():
        karakter_kucuk= karakter.lower()

        #sesli harf kontrolü
        if karakter in sesli_harfler:
            sesli_sayisi +=1

        #harf frekans sayısı
        if karakter_kucuk in harf_frekansi:
            harf_frekansi[karakter_kucuk] +=1
        else:
            harf_frekansi[karakter_kucuk] =1
print("\n---ANALİZ SONUÇLARI---")
print(f"Toplam Karakterler (Boşluklar dahil): {len(metin)}")
print(f"Toplam Sesli Harf Sayısı: {sesli_sayisi}")

print("\nHarf Kullanım Sayısı: ")
for harf, sayi in harf_frekansi.items():
    print(f"'{harf}' harfi -> {sayi} kez kullanılmış.")