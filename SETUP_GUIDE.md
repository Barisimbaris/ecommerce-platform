# 📖 Detaylı Kurulum Rehberi

Bu rehber, E-Commerce Platform projesini adım adım kurmak için tüm detayları içerir.

## 📋 Gereksinimler

- Python 3.10 veya üzeri
- pip (Python paket yöneticisi)
- Git
- Sanal ortam (venv) desteği

## 🚀 Hızlı Başlangıç (Linux/Mac)

```bash
# 1. Projeyi klonla
git clone https://github.com/yourusername/ecommerce-platform.git
cd ecommerce-platform

# 2. Kurulum scriptini çalıştır
chmod +x setup.sh
./setup.sh

# 3. Sunucuyu başlat
python manage.py runserver
```

## 🪟 Windows Kurulumu

### Adım 1: Projeyi İndirin
```bash
git clone https://github.com/yourusername/ecommerce-platform.git
cd ecommerce-platform
```

### Adım 2: Virtual Environment Oluşturun
```bash
python -m venv venv
venv\Scripts\activate
```

### Adım 3: Bağımlılıkları Yükleyin
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Adım 4: Veritabanını Oluşturun
```bash
python manage.py makemigrations
python manage.py migrate
```

### Adım 5: Örnek Veri Oluşturun (Opsiyonel)
```bash
python manage.py create_sample_data
```

### Adım 6: Admin Kullanıcısı Oluşturun
```bash
python manage.py createsuperuser
```

Kullanıcı adı, e-posta ve şifre girmeniz istenecek.

### Adım 7: Static Dosyaları Toplayın
```bash
python manage.py collectstatic --noinput
```

### Adım 8: Sunucuyu Başlatın
```bash
python manage.py runserver
```

Tarayıcınızda `http://localhost:8000` adresini açın!

## 🗄️ Veritabanı Yapılandırması

### SQLite (Varsayılan - Development)
Proje varsayılan olarak SQLite kullanır. Herhangi bir ek yapılandırma gerektirmez.

### PostgreSQL (Production)

1. PostgreSQL'i yükleyin ve veritabanı oluşturun:
```sql
CREATE DATABASE ecommerce_db;
CREATE USER ecommerce_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE ecommerce_db TO ecommerce_user;
```

2. `settings.py` dosyasında veritabanı ayarlarını güncelleyin:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ecommerce_db',
        'USER': 'ecommerce_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

3. PostgreSQL adapter'ı yükleyin:
```bash
pip install psycopg2-binary
```

## 🔐 Güvenlik Ayarları

### Production İçin Önemli!

1. `.env` dosyası oluşturun:
```bash
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

2. `settings.py` dosyasını güncelleyin:
```python
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='').split(',')
```

3. Secret key oluşturun:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

## 📱 API Kullanımı

Proje REST API içerir. API dokümantasyonu:

### Endpoints

**Kategoriler:**
- `GET /api/categories/` - Tüm kategoriler
- `GET /api/categories/{slug}/` - Kategori detayı

**Ürünler:**
- `GET /api/products/` - Tüm ürünler
- `GET /api/products/{id}/` - Ürün detayı
- `GET /api/products/featured/` - Öne çıkan ürünler
- `GET /api/products/{id}/related/` - İlgili ürünler

### Filtreleme ve Arama

```bash
# Kategoriye göre filtrele
GET /api/products/?category=1

# Arama yap
GET /api/products/?search=laptop

# Sıralama
GET /api/products/?ordering=-price  # Fiyata göre azalan
GET /api/products/?ordering=price   # Fiyata göre artan
```

## 🎨 Özelleştirme

### Tema Renkleri

`static/css/main.css` dosyasındaki CSS değişkenlerini düzenleyin:

```css
:root {
    --primary-color: #2563eb;    /* Ana renk */
    --secondary-color: #1e40af;  /* İkincil renk */
    --accent-color: #f59e0b;     /* Vurgu rengi */
    /* ... */
}
```

### Logo ve Site Adı

`templates/base/base.html` dosyasında logoyu değiştirin:
```html
<a href="{% url 'products:home' %}" class="logo">🛍️ YourBrand</a>
```

## 🧪 Test

Testleri çalıştırın:
```bash
python manage.py test
```

Belirli bir app için test:
```bash
python manage.py test products
```

## 📦 Production'a Alma

### 1. Debug Modunu Kapatın
```python
DEBUG = False
```

### 2. Static Dosyaları Toplayın
```bash
python manage.py collectstatic
```

### 3. Gunicorn ile Çalıştırın
```bash
pip install gunicorn
gunicorn ecommerce.wsgi:application --bind 0.0.0.0:8000
```

### 4. Nginx Yapılandırması

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        root /path/to/project;
    }
    
    location /media/ {
        root /path/to/project;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 🐛 Sorun Giderme

### Port Zaten Kullanımda
```bash
# Farklı bir port kullanın
python manage.py runserver 8080
```

### Static Dosyalar Yüklenmiyor
```bash
python manage.py collectstatic --clear --noinput
```

### Migration Hataları
```bash
python manage.py makemigrations
python manage.py migrate --run-syncdb
```

### Import Hataları
```bash
pip install -r requirements.txt --force-reinstall
```

## 📞 Destek

Sorun yaşıyorsanız:
1. [Issues](https://github.com/yourusername/ecommerce-platform/issues) sayfasını kontrol edin
2. Yeni bir issue açın
3. [Tartışmalar](https://github.com/yourusername/ecommerce-platform/discussions) sayfasına bakın

## 🎓 Ek Kaynaklar

- [Django Dokümantasyonu](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Python Decouple](https://pypi.org/project/python-decouple/)

---

**İyi kodlamalar! 🚀**
