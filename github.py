import json
import os

DOSYA = "telefonlar.json"


class Telefon:
    def __init__(self, marka, model, fiyat):
        self.marka = marka
        self.model = model
        self.fiyat = fiyat

    def to_dict(self):
        return {
            "marka": self.marka,
            "model": self.model,
            "fiyat": self.fiyat
        }


def oku():
    if not os.path.exists(DOSYA):
        return []
    try:
        with open(DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def yaz(veri):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=4)


while True:
    print("\n=== TELEFON SİSTEMİ ===")
    print("1 - Ekle")
    print("2 - Listele")
    print("3 - Sil")
    print("4 - Çıkış")

    secim = input("Seçim: ")

    if secim == "1":
        marka = input("Marka: ")
        model = input("Model: ")
        fiyat = int(input("Fiyat: "))

        veri = oku()
        telefon = Telefon(marka, model, fiyat)

        veri.append(telefon.to_dict())
        yaz(veri)

        print("Telefon eklendi")

    elif secim == "2":
        veri = oku()

        print("\n--- TELEFON LİSTESİ ---")
        if len(veri) == 0:
            print("Liste boş")
        else:
            for tel in veri:
                print(f"{tel['marka']} {tel['model']} | {tel['fiyat']} TL")

    elif secim == "3":
        model = input("Silinecek model: ")

        veri = oku()
        yeni_liste = []
        silindi = False

        for tel in veri:
            if tel["model"] == model:
                silindi = True
                print("Silindi:", tel["model"])
            else:
                yeni_liste.append(tel)

        yaz(yeni_liste)

        if not silindi:
            print("Telefon bulunamadı")

    elif secim == "4":
        print("Çıkış yapılıyor...")
        break

    else:
        print("Hatalı seçim")