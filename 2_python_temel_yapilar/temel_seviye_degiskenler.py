"""
- Değişken Kavramı: veriyi saklamak için kullandığımız isimlendirilmiş bir alandır.
    - değişken = bilgiyi tuttuğumuz kutu
    - değişkenlerin isimlendirme kuralları:
        - rakamla başlanmaz: 1_var = 
        - boşluk içermer kaan hoca = 
        - özel karakter içermez önemli_değişken
        - büyük küçük harf duyarlıdır degisken ile Degisken aynı değildir neden çünkü d-D farklı harflerdir ve büyük-küçük harf duyarlılığı vardır.
- Integer: tam sayıları temsil eden değişken tipimiz. 
- float: ondalıklı sayıları temsil eder.
- string: metinsel verileri temsil eder
- Veri tipi kontrolü ve Tip dönüşümleri: bir değişkenin hangi veri tipinde olduğunu öğrenmek ve veri tipleri arasında dönüşüm yapmak
- liste: birden fazla veriyi tel bir değişken içerisinde saklamamızı sağlar
    - indeksleme ve slicing
    - list metotları
- tuple: birden fazla veriyi saklayan bir veri yapısıdır, tuple değiştirilemez.
- sözlük (dictionary): verileri anahtar-değer (key-value) mantığıyla saklar.
- set: benzersiz yani unique elemanlardan oluşan bir veri yapısıdır. Aynı elemandan birden fazla kez olamaz.
- veri yapıları arasındaki farklar: liste, tuple, sözlük, set
"""

# integer (int)
# yaş =  özel karakter içeriri
# 1_yas = rakamla baslanmaz
# ogrenci yas = boşluk içermez

yas = 35
ogrenci_sayisi = 55000
sicaklik = -15 

print(yas)
print(35)

# hesaplama
a = 10
b = 5 

toplam = a + b # a ve b değerlerini toplamış oluruz
print(toplam)

carpma = a * b
print(carpma)

cikarma = a - b
print(cikarma)

bolme = a/b
print(bolme)

# gercek hayat örneği: ürün sayısı var ve her bir ürünün birim fiyatı, amaç: toplam ürün fiyatı
urun_sayisi = 8 # 8 adet ürün var
birim_fiyat = 10 # birim fiyat 10 tl

toplam = urun_sayisi * birim_fiyat
print(toplam)

# # zam uygulaması
# birim_fiyat = 10 # ürünün birim fiyatı 10 tl
# yuzde = int(input("Yüzdeyi yazın: "))
# print(yuzde)
# zamli_fiyat = birim_fiyat + birim_fiyat*yuzde/100
# print(zamli_fiyat)

# float
pi = 3.14
# pi = 3,14bu yanlış
sicaklik = 35.5
urun_fiyati = 99.99

print(sicaklik)

# matematiksel işlemler
a = 3.5
b = 2.0 


# slicing
t = (10, 20, 30, 40)
print(t[1:3]) # (20, 30)

# tek elemanlı tuple
x = (5) # x = 5
print(type(x)) # tuple? int? cevap <class 'int'>

x = (5,)
print(type(x)) # <class 'tuple'>

# tuple unpacking 
koordinat = (10, 20)
x, y = koordinat
print(x) # 10
print(y) # 20

# tuple metotları
t = (20, 20, 30, 40)

print(t.count(20)) # 2
print(t.index(30)) # 2

# sözlük (dictionary)
ogrenci = { # isim = anahtar, ali = key değeri -> {anahtar: değer}
    "isim": "ali", 
    "yas": 25,
    "bolum": "bilgisayar"
}

print(ogrenci)

# dictionary ye erişim
print(ogrenci["isim"]) # ali
print(ogrenci["yas"])

# dictionary yeni değer ekleme
ogrenci["not"] = 85
print(ogrenci) # {'isim': 'ali', 'yas': 25, 'bolum': 'bilgisayar', 'not': 85}

# dictionary değer güncelleme
ogrenci["yas"] = 26
print(ogrenci) # {'isim': 'ali', 'yas': 26, 'bolum': 'bilgisayar', 'not': 85}

# dictionary eleman silme
del ogrenci["bolum"]
print(ogrenci) # {'isim': 'ali', 'yas': 26, 'not': 85}

# anahtarları ve değerleri al
print(ogrenci.keys()) # anahtarlar
print(ogrenci.values()) # değerler
print(ogrenci.items()) # anahtar - değer 

"""
dict_keys(['isim', 'yas', 'not'])
dict_values(['ali', 26, 85])
dict_items([('isim', 'ali'), ('yas', 26), ('not', 85)])
"""

# set
sayilar = {1, 2, 3, 4}
print(sayilar) # {1, 2, 3, 4}

# set tekrar eden elemanlar
sayilar = {1, 2, 2, 3, 3, 3}
print(sayilar) # {1, 2, 3}

# set özellikleri: setler sırasızdır yani indeksi yoktur
# print(sayilar[2]) # TypeError: 'set' object is not subscriptable

# listeyi set e çevirme
liste = [1, 2, 2, 3, 4, 4]
benzersiz = set(liste)
print(benzersiz) # {1, 2, 3, 4}

# set eleman ekleme
sayilar.add(5)
print(sayilar) # {1, 2, 3, 5}

# set eleman silme
sayilar.remove(2)
print(sayilar) # {1, 3, 5}

# set işlemleri
a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b)) # birleşim {1, 2, 3, 4, 5}
print(a.intersection(b)) # kesişim {3}
print(a.difference(b)) # fark {1, 2}

"""
liste:
    - sıralıdır, değiştirilebilir, tekrar eden elemanlara izin verir
    - liste = [1, 2, 3]
    - kullanım: eleman sırası önemliyse, veri güncellenecekse
    - numpy array in temelini oluşturmaktadır

Tuple:
    - sıralıdır, değiştirilemez, tekrar eden elemanlara izin verir
    - tuple = (1, 2, 3, 4)    
    - kullanım: veri sabit kalacaksa, güvenli yapı gerekiyorsa

dictionary:
    - anahtar-değer (key-value pair)
    - anahtarlar benzersizdir
    - değerler tekrar edebilir
    - değiştirilebilir
    - ogrenci = {"isim":"kaan", "yas": 35}
    - anlamlı veri saklamak, etiketli veri tutmak
    - pandas dataframe temelini oluşturur

Set:
    - sırasızdır, tekrar eden elemanları kabul etmez, değiştirilebilir
    - set = {1, 2, 3, 4}
    - kullanım: tekrar eden değerleri temizlemek için, küme işlemleri yapmak için
"""