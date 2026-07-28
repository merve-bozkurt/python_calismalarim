# 3x3'lük boş koltuk matrisi
koltuklar = [
    ["[1]", "[2]", "[3]"],
    ["[4]", "[5]", "[6]"],
    ["[7]", "[8]", "[9]"]
]

while True:
    print("\n--- MEVCUT KOLTUKLAR ---")
    for satir in koltuklar:
        print(" ".join(satir)) # Koltukları yan yana basar
    
    secim = input("\nRezerve etmek istediğiniz koltuk no (Çıkış için 'q'): ")
    
    if secim == "q":
        print("Sistemden çıkıldı.")
        break
    
    # Koltuğu bulup [X] yapma döngüsü
    dolu_yapildi = False
    for satir in koltuklar:
        for i in range(len(satir)):
            if satir[i] == f"[{secim}]":
                satir[i] = "[X]"
                dolu_yapildi = True
                print(f"{secim} numaralı koltuk rezerve edildi!")
                break
    
    if not dolu_yapildi:
        print("Geçersiz veya zaten dolu bir koltuk seçtiniz!")