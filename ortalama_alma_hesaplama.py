name=input("Öğrencinin adını giriniz.:")
note1=int(input("Birinci notu giriniz.:"))
note2=int(input("İkinci notu giriniz.:"))

average=(note1+note2)/2  #int çevirme işlemi burada da yaapılabilirdi fakat alma işleminde yapmak daha mantıklı.

print("Öğrencinin not ortalaması:",average)

if average>=95 :
    print("Öğrenci dersten geçti. Harf notu AA.") 
elif average>=90:
    print("Öğrenci dersten geçti. Harf notu BA.")
elif average>=85:
    print("Öğrenci dersten geçti. Harf notu BB.")
elif average>=75:
    print("Öğrenci dersten geçti. Harf notu CB.")   
elif average>=65:
    print("Öğrenci dersten geçti. Harf notu CC.")   
elif average>=55:
    print("Öğrenci dersten koşullu geçti. Harf notu DC.")
elif average>=50:
    print("Öğrenci dersten koşullu geçti. Harf notu DD.")
else:
    print("Öğrenci dersten kaldı. Harf notu FF.")   
    
input("Çıkmak için enter tuşuna basınız.")