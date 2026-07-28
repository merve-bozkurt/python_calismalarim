kullanicilar = {
    ("admin.com", "admin"): "12345.",
    ("admin2.com", "admin2"): "13579.",
    ("kullanıcı.com", "kullanıcı"): "135791214.",
    ("üye34.com", "üye34"): "Istanbul.34",
    ("admin3.com", "admin3"): "admin3."
}

username = input("Kullanıcı adını giriniz.: ")

bulunan_sifre = None

#Sözlük üzerinde döngü kurarak kullanıcının varlığını arama
for isimler, sifre in kullanicilar.items():
    if username in isimler:
        bulunan_sifre = sifre
        break
#Şifre doğrulama kontrolü
if bulunan_sifre:
    password=input("Şifrenizi Giriniz:")
    if password== bulunan_sifre:
        print("Giriş başarılı.")
    else:
        print("Giriş başarısız. Şifre hatalı.")
else:
    print("Kullanıcı adı bulunamadı.")