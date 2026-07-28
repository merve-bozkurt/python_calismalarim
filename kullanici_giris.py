username= input("Kullanıcı adınızı giriniz.:")

if username=="admin.com" or username=="admin":
    password=input("Şifrenizi giriniz.:")
    if password=="12345.":
        print("Giriş başarılı.")
    else:
        print("Giriş başarısız.")

elif username=="admin2.com" or username=="admin2":
    password=input("Şifrenizi giriniz.:")
    if password=="13579.":
        print("Giriş başarılı.")
    else:
        print("Giriş başarısız.")

elif username=="kullanıcı.com" or username=="kullanıcı":
    password=input("Şifrenizi giriniz.:")
    if password=="13579.":
        print("Giriş başarılı.")
    else:
        print("Giriş başarısız.")

elif username=="üye34.com" or username=="üye34":
    password=input("Şifrenizi giriniz.:")
    if password=="Istanbul.34":
        print("Giriş başarılı.")
    else:
        print("Giriş başarısız.")

elif username=="admin3.com" or username=="admin3":
    password=input("Şifrenizi giriniz.:")
    if password=="admin3.":
        print("Giriş başarılı.")
    else:
        print("Giriş başarısız.")
else:
    print("Kullanıcı adı hatalı.")
