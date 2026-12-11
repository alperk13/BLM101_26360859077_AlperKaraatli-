#Sanal donanım durum paneli(Bit maskeleme konsolu)

#Bit 0'dan Bit 7'ye 8 donanım özelliğini tutan liste

ozellikler=["Guc","Wifi","Bluetooth","Kamera","Mikrofon","Ekran","Ucak Modu","Konum"]
# Bu fonksiyon sayının ikilik/onluk halini ve tüm özelliklerin 0/1 durumunu ekrana yazdırır.
def panel(durum):
    ikilik_sistem=format(durum,"08b")
    print()
    print(f"Sayinin güncel bayti:{ikilik_sistem}, onluk degeri:{durum}")
    print("-"*47)

    
    for i in range(7,-1,-1):
        bit =(durum>>i)&1
        print(f"{8-i}-{ozellikler[i]:10} {bit:<10}",end=" ")
        print()
    print("-"*47)

# Bu fonksiyon paneli basar ve Bitwise AND (&) ile açık olan donanımları listeler.
def durumlari_gör(durum):
    panel(durum)
    aciklar=[]  
    for i in range(7,-1,-1):
        if durum&(1<<i):
            aciklar.append(ozellikler[i])
    if len(aciklar)>0:
        print("Acik donanimlar:",aciklar)
    else:   
        print("\n DURUM: Tum donanimlar su an kapali.")
            

# Bu fonksiyon maske üretip Bitwise OR (|) ile ilgili biti 1 yapar (özelliği açar).
def ozellik_ac(durum,bit_no):
    maske = 1 << bit_no
    return durum | maske
# Bu fonksiyon maskeyi NOT (~) ile tersleyip Bitwise AND (&) ile ilgili biti 0 yapar (kapatır).
def ozellik_kapat(durum,bit_no):
    maske = 1 << bit_no
    return durum & (~maske)
# Bu fonksiyon Bitwise XOR (^) ile hedef biti tersine çevirir (1 ise 0, 0 ise 1 yapar).
def ozellik_tersine_cevir(durum,bit_no):
    maske = 1 << bit_no
    return durum ^ maske

durum=0
panel(durum)    
# Kullanıcıya menü sunan ve seçime göre bit işlemlerini çalıştıran ana döngü
while True:
    print("\n-----MENU-----")
    print("\n1-Durumlari gör")
    print("2-Bir Ozelligi Ac")
    print("3-Bir Ozelligi Kapat")
    print("4-Bir Ozelligi Tersine Cevir")
    print("0-Cikis\n")

    secim=input("Seciminiz: ")

    if(secim =="1"):
        durumlari_gör(durum)

    elif(secim=="2"):
        sayi = int(input("\n1-8 acilacak ozellik: ")) 
        if(1<=sayi<=8):
            durum=ozellik_ac(durum,8-sayi)
            panel(durum)
        else:
            print("Hata: Lutfen 1 ile 8 arasi bir sayi girin!")    

    elif(secim=="3"):
        sayi = int(input("\n1-8 kapatilacak ozellik: ")) 
        if(1<=sayi<=8):
            durum=ozellik_kapat(durum,8-sayi)
            panel(durum)
        else:
            print("Hata: Lutfen 1 ile 8 arasi bir sayi girin!")

    elif(secim=="4"):
        sayi=int(input("\n1-8 terslencek ozellik: "))
        if(1<=sayi<=8):
            durum=ozellik_tersine_cevir(durum,8-sayi)
            panel(durum)
        else:
            print("Hata: Lutfen 1 ile 8 arasi bir sayi girin!")

    elif(secim=="0"):
        print("Programdan cikiliyor...")
        break 
    else:
        print("Gecersiz secim")   
