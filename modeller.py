class Ekipman:
    def __init__(self, id, ad, takim, durum, eklenme_tarihi=None):
        self.id = id
        self.ad = ad
        self.takim = takim
        self.durum = durum
        self.eklenme_tarihi = eklenme_tarihi

    def ozet(self):
        return (
            f"{self.id} - {self.ad} - {self.takim} - "
            f"{self.durum} - {self.eklenme_tarihi}"
        )

    def to_dict(self):
        return {
            "tur": self.__class__.__name__,
            **vars(self)
        }

class ElektronikEkipman(Ekipman):
    def __init__(self, id, ad, takim, durum, voltaj,
                 eklenme_tarihi=None):
        super().__init__(id, ad, takim, durum, eklenme_tarihi)
        self.voltaj = voltaj

    def ozet(self):
        return f"{super().ozet()} - Voltaj {self.voltaj}"

class MekanikEkipman(Ekipman):
    def __init__(self, id, ad, takim, durum, agirlik,
                 malzeme, eklenme_tarihi=None):
        super().__init__(id, ad, takim, durum, eklenme_tarihi)
        self.agirlik = agirlik
        self.malzeme = malzeme

    def ozet(self):
        return (
            f"{super().ozet()} - Ağırlık {self.agirlik}"
            f" - Malzeme {self.malzeme}"
        )