from rest_framework import serializers
from .models import Category, Product, ProductImage


class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'image', 'product_count', 'created_at']
    
    def get_product_count(self, obj):
        return obj.products.count()


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'alt_text']


class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    final_price = serializers.DecimalField(source='get_final_price', max_digits=10, decimal_places=2, read_only=True)
    discount_percentage = serializers.IntegerField(source='get_discount_percentage', read_only=True)
    in_stock = serializers.BooleanField(source='is_in_stock', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'slug', 'category_name', 'price', 'discount_price', 
                 'final_price', 'discount_percentage', 'image', 'stock', 'in_stock', 'featured']


class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    final_price = serializers.DecimalField(source='get_final_price', max_digits=10, decimal_places=2, read_only=True)
    discount_percentage = serializers.IntegerField(source='get_discount_percentage', read_only=True)
    in_stock = serializers.BooleanField(source='is_in_stock', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'slug', 'category', 'description', 'price', 
                 'discount_price', 'final_price', 'discount_percentage', 'image', 
                 'images', 'stock', 'in_stock', 'available', 'featured', 
                 'created_at', 'updated_at']
