import random

secim = input("Yazı mı Tura mı? (yazı/tura): ").lower()
sonuc = random.choice(["yazı", "tura"])
print("Bilgisayarın seçimi:",sonuc)

if secim == sonuc:
    print("Tebrikler, kazandınız!")
else:
    print("Kaybettiniz,Tekrar deneyin!")