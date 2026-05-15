# 🚀 Türkiye Yapay Zeka Akademisi - Yapay Zeka için Python Eğitimi

Bu depo, **Türkiye Yapay Zeka Akademisi** tarafından verilen "Yapay Zeka için Python" eğitimi boyunca aldığım ders notlarını, pratik kod örneklerini ve eğitim sonunda geliştirdiğim bitirme projesini içermektedir.

Sıfırdan başlanarak veri bilimi ve makine öğrenmesine temel oluşturan kütüphanelerin (NumPy, Pandas, Matplotlib) öğrenilmesi ve Nesne Yönelimli Programlama (OOP) mantığının kavranması amaçlanmıştır.

## 🗂️ Depo İçeriği ve Klasör Yapısı

Eğitim süreci boyunca işlenen konular modüller halinde klasörlenmiştir:

* **`2_python_temel_yapilar`**: Veri tipleri, değişkenler ve operatörler.
* **`3_donguler_kontrol_yapilari`**: `if-else` yapıları, `for` ve `while` döngüleri.
* **`4_fonksiyonlar`**: Fonksiyon tanımlama, argümanlar ve `return` mantığı.
* **`5_dosya_islemleri`**: Dosya okuma ve yazma operasyonları (.txt, .csv vb.).
* **`6_hata_yonetimi`**: `try-except` blokları ile güvenli kod yazımı (Savunmacı Programlama).
* **`7_ortam_paket_yonetimi`**: Kütüphane kurulumları ve sanal ortam (virtual environment) yönetimi.
* **`8_numpy`**: Vektörel hesaplamalar, çok boyutlu diziler (arrays) ve matematiksel işlemler.
* **`9_pandas`**: Veri manipülasyonu, DataFrame yapıları, eksik veri yönetimi ve ön işleme.
* **`10_matplotlib`**: Veri görselleştirme (Scatter, Bar, Line plot vb.).
* **`11_opp`**: Nesne Yönelimli Programlama (OOP) temelleri (Sınıflar, nesneler, metotlar).
* **`12_ogrenci_not_analiz_projesi`**: Eğitim boyunca öğrenilen tüm araçların birleştirildiği kapsamlı bitirme projesi.

---

## 🌟 Bitirme Projesi: Öğrenci Not Analiz Sistemi (`12_ogrenci_not_analiz_projesi`)

Bu proje, bir `.csv` dosyasındaki öğrenci not verilerini okuyan, analiz eden, filtreleyen ve görselleştiren gelişmiş bir sistemdir. Tüm proje **Nesne Yönelimli Programlama (OOP)** prensiplerine uygun olarak tek bir sınıf (`OgrenciNotAnalizSistemi`) altında toplanmıştır.

### 🛠️ Projenin Öne Çıkan Özellikleri:
* **Gelişmiş Hata Yönetimi:** Dosya bulunamaması, boş dosya yüklenmesi, eksik sütun olması veya hatalı veri tipi girilmesi gibi kriz senaryolarına karşı `try-except` ve `raise` blokları ile savunmacı programlama (defensive programming) uygulanmıştır.
* **Veri Temizleme:** Sütun isimlerindeki gizli boşlukların temizlenmesi gibi ön işleme adımları barındırır.
* **NumPy ile İstatistik:** Sınıf ortalaması, standart sapma, en yüksek ve en düşük not hesaplamaları.
* **Pandas ile Filtreleme:** Belirli bir notun üzerindeki, belirli bir yaşın üzerindeki veya belirli bir bölümdeki öğrencilerin filtrelenmesi.
* **Matplotlib ile Görselleştirme:** Öğrenci başarı durumlarının bar plot (sütun grafiği) ile dinamik olarak çizdirilmesi.

### 💻 Kurulum ve Çalıştırma

Projeyi yerel makinenizde çalıştırmak için sisteminizde Python yüklü olmalı ve aşağıdaki kütüphanelerin kurulu olması gerekmektedir:

```bash
# Gerekli kütüphaneleri kurmak için:
pip install numpy pandas matplotlib