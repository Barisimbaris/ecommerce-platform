from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from products.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Creates sample data for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Creating sample data...'))
        
        # Create categories
        categories_data = [
            {'name': 'Elektronik', 'description': 'Elektronik ürünler'},
            {'name': 'Giyim', 'description': 'Giyim ve aksesuar'},
            {'name': 'Kitap', 'description': 'Kitaplar ve dergiler'},
            {'name': 'Ev & Yaşam', 'description': 'Ev eşyaları'},
            {'name': 'Spor & Outdoor', 'description': 'Spor malzemeleri'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = cat
            if created:
                self.stdout.write(f'Created category: {cat.name}')
        
        # Create products
        products_data = [
            {
                'name': 'Kablosuz Kulaklık Pro',
                'category': 'Elektronik',
                'description': 'Yüksek kaliteli ses deneyimi sunan kablosuz kulaklık. Aktif gürültü engelleme özelliği ile.',
                'price': Decimal('899.99'),
                'discount_price': Decimal('699.99'),
                'stock': 50,
                'featured': True,
            },
            {
                'name': 'Akıllı Saat X1',
                'category': 'Elektronik',
                'description': 'Sağlık takibi, GPS ve su geçirmez özellikli akıllı saat.',
                'price': Decimal('1299.99'),
                'discount_price': Decimal('999.99'),
                'stock': 30,
                'featured': True,
            },
            {
                'name': 'Spor Ayakkabı',
                'category': 'Giyim',
                'description': 'Rahat ve şık spor ayakkabı. Koşu ve yürüyüş için ideal.',
                'price': Decimal('499.99'),
                'stock': 100,
                'featured': True,
            },
            {
                'name': 'Klasik Gömlek',
                'category': 'Giyim',
                'description': 'Slim fit erkek gömleği. %100 pamuk.',
                'price': Decimal('249.99'),
                'discount_price': Decimal('179.99'),
                'stock': 75,
            },
            {
                'name': 'Python Programlama',
                'category': 'Kitap',
                'description': 'Yeni başlayanlar için Python programlama kitabı.',
                'price': Decimal('149.99'),
                'stock': 200,
                'featured': True,
            },
            {
                'name': 'Roman - Suç ve Ceza',
                'category': 'Kitap',
                'description': 'Dostoyevski\'nin ünlü romanı.',
                'price': Decimal('89.99'),
                'stock': 150,
            },
            {
                'name': 'Kahve Makinesi',
                'category': 'Ev & Yaşam',
                'description': 'Otomatik kahve makinesi. Cappuccino ve espresso yapabilir.',
                'price': Decimal('1499.99'),
                'discount_price': Decimal('1199.99'),
                'stock': 25,
                'featured': True,
            },
            {
                'name': 'Blender Seti',
                'category': 'Ev & Yaşam',
                'description': '500W güçlü motor ile smoothie ve çorba yapın.',
                'price': Decimal('399.99'),
                'stock': 60,
            },
            {
                'name': 'Yoga Matı',
                'category': 'Spor & Outdoor',
                'description': 'Kaymaz, su geçirmez yoga matı. 6mm kalınlık.',
                'price': Decimal('199.99'),
                'discount_price': Decimal('149.99'),
                'stock': 80,
            },
            {
                'name': 'Dambıl Seti 20kg',
                'category': 'Spor & Outdoor',
                'description': 'Ayarlanabilir dambıl seti. 2x10kg.',
                'price': Decimal('599.99'),
                'stock': 40,
                'featured': True,
            },
        ]
        
        for prod_data in products_data:
            category_name = prod_data.pop('category')
            category = categories[category_name]
            
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'category': category,
                    **prod_data
                }
            )
            if created:
                self.stdout.write(f'Created product: {product.name}')
        
        self.stdout.write(self.style.SUCCESS('✅ Sample data created successfully!'))
        self.stdout.write(self.style.SUCCESS(f'Categories: {len(categories_data)}'))
        self.stdout.write(self.style.SUCCESS(f'Products: {len(products_data)}'))
