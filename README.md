# BLM101_26360859077_AlperKaraatli
# Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)

## Öğrenci Bilgileri
- **Ad Soyad:** Alper Karaatlı
- **Öğrenci No:** 26360859077
- **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş

## Proje Konusu
**Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bitwise & Masking)**  
*Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)*

Bu projede 8 farklı cihaz özelliğinin (`Guc`, `Wifi`, `Bluetooth`, `Kamera`, `Mikrofon`, `Ekran`, `Ucak Modu`, `Konum`) açık mı kapalı mı olduğunu 8 ayrı değişkende değil, **tek bir 8-bitlik tam sayı (`durum`)** içinde tutan bir konsol programı yazdım.

Nasıl Kullanılır?

Program ekstra bir kurulum veya harici kütüphane gerektirmez, standart Python 3 ile çalışır. src/donem-projesi.py dosyasını çalıştırdığınızda (python src/donem-projesi.py) tüm donanımlar 00000000 (kapalı) olarak başlar ve menü üzerinden bit işlemleri yapılır.

Bit Konumu	  Menü No	  Donanım Özelliği
Bit 7          	1	          Konum
Bit 6	          2	          Uçak Modu
Bit 5	          3	          Ekran
Bit 4	          4	          Mikrofon
Bit 3	          5	          Kamera
Bit 2          	6	          Bluetooth
Bit 1	          7          	Wi-Fi
Bit 0          	8          	Güç

Bunu yapıştırıp Commit changes yaptığında tertemiz görünecektir!

## Proje ve Algoritma Açıklaması
Program açıldığında `durum = 0` (`00000000`) değerinden başlar, yani başta tüm donanımlar kapalıdır. `ozellikler` listesinde 0. sıradan 7. sıraya kadar 8 donanım tutulur.

Kodda kullandığım temel fonksiyonlar şunlardır:
- **`panel(durum)`:** `format(durum, "08b")` ile `durum` sayısını 8 haneli ikilik (binary) hale çevirip onluk değeriyle birlikte ekrana yazar. `range(7, -1, -1)` döngüsüyle `(durum >> i) & 1` işlemini yaparak her özelliğin karşısına `0` (kapalı) ya da `1` (açık) basar.
- **`durumlari_gör(durum)`:** Önce `panel(durum)` ile tabloyu gösterir, sonra `durum & (1 << i)` kontrolüyle sadece açık olan özellikleri `aciklar` listesinde toplayıp yazdırır. Hepsi `0` ise tüm donanımların kapalı olduğunu söyler.
- **`ozellik_ac(durum, bit_no)`:** `1 << bit_no` ile maske oluşturup `|` (OR) operatörüyle seçilen biti `1` yapar.
- **`ozellik_kapat(durum, bit_no)`:** Maskeyi `~` (NOT) ile tersleyip `&` (AND) operatörüyle sadece seçilen biti `0` yapar.
- **`ozellik_tersine_cevir(durum, bit_no)`:** `^` (XOR) operatörüyle seçilen biti tersine çevirir (`1` ise `0`, `0` ise `1` olur).
- **Menü (`while True`):** Kullanıcı `0` diyene kadar döner. Ekranda özellikler `1-Konum` ... `8-Guc` sırasıyla gösterildiği için kullanıcıdan alınan `1–8` arası sayıyı `8 - sayi` hesabıyla gerçek bit numarasına çevirip işlemi yapar, `1 <= sayi <= 8` aralığını kontrol eder ve her işlem sonunda güncel `panel(durum)` çıktısını gösterir.
