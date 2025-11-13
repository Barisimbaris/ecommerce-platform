#!/bin/bash

# E-Commerce Platform Setup Script

echo "🚀 E-Commerce Platform Kurulumu Başlıyor..."

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python versiyon: $python_version"

# Create virtual environment
echo "📦 Virtual environment oluşturuluyor..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Virtual environment aktifleştiriliyor..."
source venv/bin/activate

# Install dependencies
echo "📚 Bağımlılıklar yükleniyor..."
pip install --upgrade pip
pip install -r requirements.txt

# Create database
echo "🗄️  Veritabanı oluşturuluyor..."
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
echo "👤 Admin kullanıcısı oluşturmak ister misiniz? (y/n)"
read -r response
if [[ "$response" == "y" ]]; then
    python manage.py createsuperuser
fi

# Collect static files
echo "📂 Static dosyalar toplanıyor..."
python manage.py collectstatic --noinput

echo "✅ Kurulum tamamlandı!"
echo ""
echo "🚀 Sunucuyu başlatmak için:"
echo "   python manage.py runserver"
echo ""
echo "📊 Admin paneline gitmek için:"
echo "   http://localhost:8000/admin"
echo ""
echo "🏠 Ana sayfaya gitmek için:"
echo "   http://localhost:8000"
