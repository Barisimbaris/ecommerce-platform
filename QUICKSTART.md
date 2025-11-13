# ⚡ Hızlı Başlangıç (5 Dakika)

Bu rehber ile projeyi 5 dakikada çalıştırabilirsiniz!

## 1️⃣ Projeyi İndirin
```bash
git clone https://github.com/yourusername/ecommerce-platform.git
cd ecommerce-platform
```

## 2️⃣ Kurulum (Otomatik)

### Linux/Mac:
```bash
chmod +x setup.sh
./setup.sh
```

### Windows:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py create_sample_data
```

## 3️⃣ Sunucuyu Başlatın
```bash
python manage.py runserver
```

## 4️⃣ Tarayıcıda Açın
🌐 Ana Sayfa: http://localhost:8000
👤 Admin Panel: http://localhost:8000/admin

## 🎯 İlk Admin Kullanıcısı

```bash
python manage.py createsuperuser
```

**Kullanıcı adı:** admin  
**E-posta:** admin@example.com  
**Şifre:** (güçlü bir şifre seçin)

## 📦 Örnek Veri Yükle

```bash
python manage.py create_sample_data
```

Bu komut otomatik olarak:
- ✅ 5 kategori
- ✅ 10 ürün
- ✅ Fiyat ve stok bilgileri

oluşturacaktır!

## 🚀 Ne Yapabilirim?

### Kullanıcı Olarak:
1. 🏠 Ana sayfada öne çıkan ürünleri görüntüle
2. 🔍 Ürünleri ara ve filtrele
3. 🛒 Sepete ürün ekle
4. 📦 Sipariş ver
5. 👤 Hesap oluştur / Giriş yap

### Admin Olarak:
1. 📊 `/admin` paneline gir
2. ➕ Yeni ürün ekle
3. 📂 Kategori yönet
4. 📋 Siparişleri görüntüle
5. 👥 Kullanıcıları yönet

## 🎨 İlk Ürün Ekleme

1. Admin panele git: http://localhost:8000/admin
2. **Products** → **Products** → **Add Product**
3. Formu doldur:
   - **Name:** Örnek Ürün
   - **Category:** Bir kategori seç
   - **Price:** 99.99
   - **Stock:** 10
4. **Save** butonuna tıkla
5. Ana sayfada ürünü gör!

## 📱 API Kullanımı

### Tüm Ürünler:
```bash
curl http://localhost:8000/api/products/
```

### Kategoriler:
```bash
curl http://localhost:8000/api/categories/
```

### Öne Çıkan Ürünler:
```bash
curl http://localhost:8000/api/products/featured/
```

## 🐛 Sorun mu Yaşıyorsunuz?

### Port 8000 kullanımda:
```bash
python manage.py runserver 8080
```

### Static dosyalar yüklenmiyor:
```bash
python manage.py collectstatic
```

### Database hataları:
```bash
python manage.py migrate --run-syncdb
```

## 📚 Daha Fazla Bilgi

- 📖 [Detaylı Kurulum Rehberi](SETUP_GUIDE.md)
- 🤝 [Katkıda Bulunma](CONTRIBUTING.md)
- 📝 [README](README.md)

## ✨ İlk Adımlar Tamamlandı!

Artık projeyi kullanmaya başlayabilirsiniz. Keyifli kodlamalar! 🎉

---

💡 **İpucu:** Herhangi bir sorun yaşarsanız [Issues](https://github.com/yourusername/ecommerce-platform/issues) sayfasından yardım alabilirsiniz.
