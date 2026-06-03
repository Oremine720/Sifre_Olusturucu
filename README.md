<div align="center">

# 🔐 Python Şifre Oluşturucu

**Güçlü, özelleştirilebilir ve rastgele şifreler üreten basit bir komut satırı uygulaması.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## 📖 Açıklama

Kullanıcının belirlediği **uzunluk** ve **karmaşıklık** seçeneklerine (büyük harf, küçük harf, rakam, özel karakter) göre güvenli şifreler üreten interaktif bir Python uygulamasıdır. Şifreler Python'un standart `random` ve `string` modülleri kullanılarak oluşturulur.

---

## ✨ Özellikler

- 🔢 **Ayarlanabilir uzunluk** (8–128 karakter)
- 🔤 **Küçük harf** (a-z) seçeneği
- 🔠 **Büyük harf** (A-Z) seçeneği
- 🔟 **Rakam** (0-9) seçeneği
- 🔣 **Özel karakter** (`!@#$%...`) seçeneği
- ✅ **Girdi doğrulama** — hatalı girişlerde kullanıcı uyarılır
- ♻️ **Tekrar üretme** — çıkmadan birden fazla şifre oluşturabilme

---

## 🚀 Kurulum & Çalıştırma

Herhangi bir ek bağımlılık gerektirmez; yalnızca **Python 3** yeterlidir.

```bash
# Depoyu klonlayın
git clone https://github.com/Oremine720/Sifre_Olusturucu.git
cd Sifre_Olusturucu

# Çalıştırın
python sifre_olusturucu.py
```

---

## 💻 Örnek Kullanım

```text
🔐 Python Şifre Oluşturucu
==============================
Şifre uzunluğunu girin (8-128): 16
Küçük Harf (a-z)? [E/H]: e
Büyük Harf (A-Z)? [E/H]: e
Rakamlar (0-9)? [E/H]: e
Özel Karakterler (!@#$...)? [E/H]: e

🔑 Oluşturulan Şifre: G7#kP2!vXq9@mB1z
```

---

## 🧩 Kod Yapısı

| Fonksiyon | Görevi |
|-----------|--------|
| `sifre_olustur(...)` | Seçilen karakter havuzundan rastgele şifre üretir |
| `kullanicidan_al()` | Kullanıcıdan uzunluk ve seçenekleri alır, doğrular |
| `main()` | Programın ana döngüsünü yönetir |

---

## 🔮 Gelecek Geliştirmeler

- [ ] Şifre güç (strength) göstergesi
- [ ] Oluşturulan şifreyi panoya kopyalama
- [ ] Grafik arayüz (Tkinter) sürümü

---

<div align="center">

**Geliştiren:** Galip Yakışan — [@Oremine720](https://github.com/Oremine720)

</div>
