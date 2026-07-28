depo = {}

while True:
    print ("\n===MARKET DEPO STOK SİSTEMİ===")
    print ("1. Stok Ekle")
    print ("2. Stok Düş(Satış)")
    print ("3. Depo Durumu Göster")
    print ("4. Çıkış")

    secim = input("Yapmak istediğiniz işlem(1-4): ")

    if secim == "1":
        urun=input("Eklenecek ürün adı: ").lower()
        miktar = int(input(f"Kaç adet {urun} eklenecek?: "))

        #sözlük mantığı : ürün depoda var mı?

        if urun in depo: 
            depo[urun] +=miktar
        else:
            depo[urun] = miktar
        print  (f"->{miktar} adet {urun} depoya eklendi.")

    elif secim=="2":
        urun= input ("Satılan ürün adı: ").lower()

        if urun in depo:
            miktar = int(input(f"Kaç adet {urun} satıldı?: "))

            #stok yeterli mi kontrolü?
            if depo[urun] >= miktar:
                depo[urun]-= miktar
                print(f"-> {miktar} adet {urun} stoktan düşüldü.")

            else:
                print(f"-> HATA: Depoda yeterli stok yok! Mevcut stok {depo[urun]}")
        else:
            print("->HATA: Bu ürün depoda kayıtlı değil!")
    elif secim == "3":
        print("\n---GÜNCEL DEPO STOKLARI---")
        if not depo: #depo boş mu kontrolü
            print("Depoda hiç ürün yok.")
        else:
            for urun_adi, stok_miktari in depo.items():
                print(f"* {urun_adi.capitalize()}: {stok_miktari} adet")

    elif secim=="4":
        print("Sistemden çıkılıyor...")
        break

    else: 
        print("Geçersiz seçim. Lütfen 1-4 arasında bir sayı girin.")