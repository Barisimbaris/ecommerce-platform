from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from products.models import Product
from .cart import Cart


@require_POST
def cart_add(request, product_id):
    """Add a product to the cart"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    
    if product.stock >= quantity:
        cart.add(product=product, quantity=quantity, override_quantity=False)
        messages.success(request, f'{product.name} sepete eklendi!')
    else:
        messages.error(request, 'Üzgünüz, yeterli stok bulunmamaktadır.')
    
    return redirect('cart:cart_detail')


@require_POST
def cart_remove(request, product_id):
    """Remove a product from the cart"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f'{product.name} sepetten çıkarıldı.')
    return redirect('cart:cart_detail')


@require_POST
def cart_update(request, product_id):
    """Update product quantity in the cart"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0 and product.stock >= quantity:
        cart.update_quantity(product, quantity)
        messages.success(request, 'Sepet güncellendi.')
    elif quantity <= 0:
        cart.remove(product)
        messages.info(request, f'{product.name} sepetten çıkarıldı.')
    else:
        messages.error(request, 'Yeterli stok bulunmamaktadır.')
    
    return redirect('cart:cart_detail')


def cart_detail(request):
    """Display the cart"""
    cart = Cart(request)
    return render(request, 'cart/detail.html', {'cart': cart})
