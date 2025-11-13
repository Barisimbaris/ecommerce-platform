from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem
from .forms import OrderCreateForm
from cart.cart import Cart


def order_create(request):
    """Create a new order"""
    cart = Cart(request)
    
    if len(cart) == 0:
        messages.warning(request, 'Sepetiniz boş!')
        return redirect('products:product_list')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            order.save()
            
            # Create order items
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
                
                # Update product stock
                product = item['product']
                product.stock -= item['quantity']
                product.save()
            
            # Clear the cart
            cart.clear()
            
            messages.success(request, f'Siparişiniz başarıyla oluşturuldu! Sipariş numaranız: {order.id}')
            return redirect('orders:order_detail', order_id=order.id)
    else:
        # Pre-fill form if user is authenticated
        initial_data = {}
        if request.user.is_authenticated:
            initial_data = {
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'email': request.user.email,
            }
        form = OrderCreateForm(initial=initial_data)
    
    return render(request, 'orders/create.html', {'cart': cart, 'form': form})


def order_detail(request, order_id):
    """Display order details"""
    order = get_object_or_404(Order, id=order_id)
    
    # Check if user has permission to view this order
    if order.user and request.user != order.user and not request.user.is_staff:
        messages.error(request, 'Bu siparişi görüntüleme yetkiniz yok.')
        return redirect('products:home')
    
    return render(request, 'orders/detail.html', {'order': order})


@login_required
def order_list(request):
    """List user's orders"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/list.html', {'orders': orders})
