from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'get_full_name', 'email', 'city', 
                   'status', 'paid', 'created_at', 'get_total_cost']
    list_filter = ['status', 'paid', 'created_at', 'updated_at']
    list_editable = ['status', 'paid']
    search_fields = ['id', 'first_name', 'last_name', 'email', 'phone']
    inlines = [OrderItemInline]
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Sipariş Bilgileri', {
            'fields': ('user', 'status', 'paid', 'tracking_number')
        }),
        ('Müşteri Bilgileri', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Adres Bilgileri', {
            'fields': ('address', 'city', 'postal_code', 'country')
        }),
    )


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'product', 'price', 'quantity', 'get_cost']
    list_filter = ['order__created_at']
    raw_id_fields = ['order', 'product']
