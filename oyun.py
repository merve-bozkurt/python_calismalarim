#random tutulan sayıyı tahmin etme oyunu kodluyoruz

import random


number=random.randint(1,100)
attempt=0
while True:
    estimated=int(input("Tahmin ettiğiniz sayıyı giriniz.: (1-100)"))
    attempt+=1
    if number==estimated:
            print("Tebrikler, {}. denemede bildiniz...".format(attempt))
            input("Çıkmak için enter tuşuna basınız.")
            break
    elif number<estimated:
            print("Daha küçük sayı dene.")
    elif number>estimated:
            print("Daha büyük sayı dene.")
    else:
            print("Bilemediniz... ")

