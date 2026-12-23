import json
import random
import math
from pathlib import Path

from modeller import Ekipman, ElektronikEkipman, MekanikEkipman


TAKIMLAR = ("İka", "Roket", "Yapay Zeka")
DURUMLAR = ("Sağlam", "Bakımda", "Arızalı")

DOSYA = Path(__file__).with_name("envanter.json")
envanter = {}

def kaydet():
    try:
        veriler = {
            id: ekipman.to_dict()
            for id, ekipman in envanter.items()
        }

        with open(DOSYA, "w") as dosya:
            json.dump(veriler, dosya, ensure_ascii=False, indent=4)

    except OSError as hata:
        print(str(hata))

def yukle():
    try:
        with open(DOSYA, "r") as dosya:
            veriler = json.load(dosya)

        siniflar = {
            "Ekipman": Ekipman,
            "ElektronikEkipman": ElektronikEkipman,
            "MekanikEkipman": MekanikEkipman
        }

        kayitlar = {}

        for id, veri in veriler.items():
            tur = veri.pop("tur")
            kayitlar[id] = siniflar[tur](**veri)

        envanter.update(kayitlar)
        return True

    except (OSError, ValueError, TypeError, KeyError, AttributeError) as hata:
        print(hata)
        return False

def secim(baslik, secenekler):
    while True:
        print(f"\n{baslik}")

        for i, secenek in enumerate(secenekler, 1):
            print(f"{i}. {secenek}")

        try:
            secim = int(input("Seçim: "))

            if 1 <= secim <= len(secenekler):
                return secenekler[secim - 1]

            print("Geçersiz seçim")

        except ValueError:
            print("Lütfen bir sayı girin")


def sayi(mesaj):
    while True:
        try:
            deger = float(input(mesaj).replace(",", "."))

            if not math.isfinite(deger) or deger <= 0:
                print("Geçerli bir sayı girin")
                continue

            return deger

        except:
            print("Geçerli bir sayı girin")

def metin(mesaj):
    while True:
        metin = input(mesaj)

        if metin: return metin

        print("Alan boş bırakılamaz")

def id_function():
    while True:
        id = "HT-" + f"{random.randint(100000, 999999)}"

        if id not in envanter: return id

def ekipman_ekle():
    tur = secim("Ekipman türü", ("Elektronik", "Mekanik"))
    ad = metin("Ekipman adı: ")
    takim = secim("Takım: ", TAKIMLAR)
    durum = secim("Durum: ", DURUMLAR)
    id = id_function()

    if tur == "Elektronik":
        voltaj = sayi("Voltaj: ")
        ekipman = ElektronikEkipman(id, ad, takim, durum, voltaj)

    else:
        agirlik = sayi("Ağırlık: ")
        malzeme = metin("Malzeme: ")
        ekipman = MekanikEkipman(
            id, ad, takim, durum, agirlik, malzeme
        )

    envanter[id] = ekipman
    kaydet()
    print(f"Ekipman eklendi: {id}")

def listele(kayitlar=None):
    if kayitlar is None:
        kayitlar = envanter.values()

    kayitlar = list(kayitlar)

    if not kayitlar:
        print("Ekipman bulunamadı")
        return

    for ekipman in kayitlar:
        print(ekipman.ozet())

def arama():
    query = metin("Ekipman adı veya ID: ")

    sonuclar = [
        ekipman for ekipman in envanter.values()
        if query in ekipman.ad.casefold()
        or query in ekipman.id.casefold()
    ]

    listele(sonuclar)

def durum_guncelle():
    id = input("ID: ").upper()

    if id not in envanter:
        print("Ekipman bulunamadı")
        return

    envanter[id].durum = secim("Yeni durum", DURUMLAR)
    kaydet()
    print("Durum güncellendi")

def sil():
    id = input("Silinecek ekipman ID: ").upper()

    if id not in envanter:
        print("Ekipman bulunamadı")
        return

    del envanter[id]
    kaydet()
    print("Ekipman silindi.")


def takim_filtre():
    takim = secim("Takım seçin", TAKIMLAR)

    listele([
        ekipman for ekipman in envanter.values()
        if ekipman.takim == takim
    ])

def ozet_goster():
    aktif_durumlar = {
        ekipman.durum for ekipman in envanter.values()
    }

    aktif_kategoriler = {
        type(ekipman).__name__
        for ekipman in envanter.values()
    }

    print(f"\nToplam ekipman {len(envanter)}")
    print("Aktif durumlar", ", ".join(sorted(aktif_durumlar)))
    print("Aktif kategoriler", ", ".join(sorted(aktif_kategoriler)))

    print("\nDurum: ")

    for durum in DURUMLAR:
        adet = sum(
            ekipman.durum == durum
            for ekipman in envanter.values()
        )
        print(f"{durum}: {adet}")

    print("\nTakım durumu:")

    for takim in TAKIMLAR:
        adet = sum(
            ekipman.takim == takim
            for ekipman in envanter.values()
        )
        print(f"{takim}: {adet}")

def main():
    if not yukle(): return

    islemler = {
        1: ekipman_ekle,
        2: listele,
        3: arama,
        4: durum_guncelle,
        5: sil,
        6: ozet_goster,
        7: takim_filtre
    }

    while True:
        print("""
HoriTech Envanter Takip Sistemi

1. Ekipman ekle
2. Ekipmanları listele
3. Ekipman ara
4. Durum güncelle
5. Ekipman sil
6. Özet rapor
7. Takıma göre filtrele
0. Çıkış
""")

        try:
            secim = int(input("Seçiminiz: "))

            if secim == 0:
                kaydet()
                print("Program kapatıldı.")
                break

            if secim in islemler:
                islemler[secim]()
            else:
                print("Geçersiz seçim")

        except ValueError:
            print("Lütfen geçerli bir sayı girin")

        except (KeyboardInterrupt, EOFError):
            kaydet()
            break

if __name__ == "__main__":
    main()