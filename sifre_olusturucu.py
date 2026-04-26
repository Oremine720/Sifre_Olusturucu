import random
import string   

KUCUK_HARF = string.ascii_lowercase
BUYUK_HARF = string.ascii_uppercase
RAKAMLAR = string.digits
OZEL_KARAKTERLER = string.punctuation 

def sifre_olustur(uzunluk,kucuk=True, buyuk=True,rakam =True,ozel = True):

    havuz = ""

    if kucuk: 
        havuz += KUCUK_HARF
    if buyuk:
        havuz += BUYUK_HARF
    if rakam:
        havuz += RAKAMLAR
    if ozel:
        havuz += OZEL_KARAKTERLER

    if not havuz:
        raise ValueError("En az bir karakter türü seçilmelidir.")
    

    sifre = ''.join(random.choice(havuz) for _ in range(uzunluk))

    return sifre

def kullanicidan_al():
    print("\n🔐 Python Şifre Oluşturucu")
    print("=" * 30)

    while True:
        try:
            uzunluk = int(input("Şifre uzunluğunu girin (8-128): "))
            if 8 <= uzunluk <= 128:
                break
            print("⚠️ Lütfen 8 ile 128 arasında bir sayı gir.")
        except ValueError:
            print("⚠️ Geçersiz giriş. Lütfen bir sayı girin.")

    kucuk = input("Küçük Harf (a-z)? [E/H]: ").lower()!='h'
    buyuk = input("Büyük Harf (A-Z)? [E/H]: ").lower()!='h'
    rakam = input("Rakamlar (0-9)? [E/H]: ").lower()!='h'
    ozel = input("Özel Karakterler (!@#$...)? [E/H]: ").lower()!='h'

    return uzunluk, kucuk, buyuk, rakam, ozel

def main():
    while True:

        uzunluk, kucuk, buyuk, rakam, ozel = kullanicidan_al()
        try:
            sifre = sifre_olustur(uzunluk, kucuk, buyuk, rakam, ozel)
            print(f"\n🔑 Oluşturulan Şifre: {sifre}\n")
        except ValueError as e:
            print(f"⚠️ Hata: {e}")

        devam = input("Başka bir şifre oluşturmak ister misiniz? [E/H]: ").lower()
        if devam != 'e':
            print("👋 Programdan çıkılıyor. Güvenli şifreler dileriz!")
            break

if __name__ == "__main__":
    main()


