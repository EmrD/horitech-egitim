takimlar = ["İka", "Roket", "Yapay Zeka"]
basvurular = []

while True:
  isim = input("İsim Soyisim (Çıkmak için q): ")

  if isim == "q":
    break

  takim = input("Takım: ")

  if takim not in takimlar:
    print("Başvuru bilgileri geçerli değil.")
    break

  puan = int(input("Teknik Puan: "))

  if not (0 <= puan <= 100):
    print("Başvuru bilgileri geçerli değil.")
    break

  durum = ""
  kod = isim[:3].upper() + "-" + str(puan)
  if puan >= 70:
    durum = "asil"
  elif 50 < puan <= 69:
    durum = "hazırlık"
  elif puan <= 50:
    durum = "yedek"

  basvuru = [kod, isim, takim, puan, durum]
  basvurular.append(basvuru)

print("Başvurular: " + str(basvurular))
asil_listesi = [b[1] for b in basvurular if b[4] == "asil"]
puanlar = [b[3] for b in basvurular]

toplam_basvuru = len(basvurular)
ortalama_puan = sum(puanlar) / toplam_basvuru if toplam_basvuru > 0 else 0

print(f"Toplam Başvuru: {toplam_basvuru} | Ortalama Puan:" f" {ortalama_puan:.2f} | Asil Listesi: {asil_listesi}")
