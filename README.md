# 🛍️ Modern E-Commerce Platform

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Django](https://img.shields.io/badge/Django-5.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A full-stack e-commerce platform built with Django, featuring a modern UI, product management, shopping cart, and order processing system.

## 🌟 Features

- ✨ Modern and responsive UI design
- 🛒 Shopping cart functionality
- 📦 Product catalog with categories
- 🔍 Advanced search and filtering
- 👤 User authentication and profiles
- 💳 Order management system
- 📊 Admin dashboard
- 📱 Mobile-friendly design
- 🎨 Beautiful product cards and layouts

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/ecommerce-platform.git
cd ecommerce-platform
```

2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create superuser
```bash
python manage.py createsuperuser
```

6. Load sample data (optional)
```bash
python manage.py loaddata sample_data.json
```

7. Run the development server
```bash
python manage.py runserver
```

Visit `http://localhost:8000` to view the application.

## 📁 Project Structure

```
ecommerce-platform/
├── ecommerce/              # Main project settings
├── products/               # Product management app
├── cart/                   # Shopping cart app
├── orders/                 # Order processing app
├── users/                  # User authentication app
├── static/                 # CSS, JS, Images
├── templates/              # HTML templates
├── media/                  # User uploaded files
└── manage.py
```

## 🛠️ Technology Stack

- **Backend**: Django 5.0
- **Database**: SQLite (dev), PostgreSQL (production ready)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design
- **Icons**: Font Awesome
- **Authentication**: Django built-in auth system

## 📸 Screenshots

### Home Page
Modern landing page with featured products and categories.

### Product Catalog
Browse products with filtering and search capabilities.

### Shopping Cart
Easy-to-use cart with quantity adjustment and price calculation.

### Admin Dashboard
Comprehensive admin panel for managing products, orders, and users.

## 🔧 Configuration

### Database Setup

For PostgreSQL (production):

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ecommerce_db',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Environment Variables

Create a `.env` file in the root directory:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

## 🎨 Customization

### Adding Products

1. Access admin panel at `/admin`
2. Navigate to Products
3. Click "Add Product"
4. Fill in details and upload images

### Modifying Styles

CSS files are located in `static/css/`:
- `main.css` - Global styles
- `products.css` - Product-specific styles
- `cart.css` - Cart and checkout styles

## 📊 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/products/` | GET | List all products |
| `/api/products/<id>/` | GET | Get product details |
| `/api/cart/add/` | POST | Add item to cart |
| `/api/cart/` | GET | View cart |
| `/api/orders/` | POST | Create order |

## 🧪 Testing

Run tests with:
```bash
python manage.py test
```

## 📈 Future Enhancements

- [ ] Payment gateway integration (Stripe/PayPal)
- [ ] Product reviews and ratings
- [ ] Wishlist functionality
- [ ] Email notifications
- [ ] Advanced analytics
- [ ] Multi-language support
- [ ] Mobile app (React Native)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Baris**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- Django documentation
- Bootstrap community
- Font Awesome icons
- Inspiration from modern e-commerce platforms

## 📞 Support

For support, email your-email@example.com or open an issue in the repository.

---

⭐ If you find this project useful, please consider giving it a star!
