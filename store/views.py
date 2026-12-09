
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db import transaction

from .models import Product, Order, OrderItem


# HOME PAGE
def home(request):
    products = Product.objects.all()

    return render(request, 'index.html', {
        'products': products
    })


# ADD PRODUCT TO CART
def add_to_cart(request, product_id):

    if request.method == 'POST':

        product = get_object_or_404(Product, id=product_id)

        cart = request.session.get('cart', {})
        product_id = str(product.id)

        if product.stock > 0:

            if product_id in cart:
                if cart[product_id] < product.stock:
                    cart[product_id] += 1
            else:
                cart[product_id] = 1

        request.session['cart'] = cart

    return redirect('cart')


# VIEW CART
def cart(request):

    cart_data = request.session.get('cart', {})
    cart_items = []
    total = 0

    for product_id, quantity in cart_data.items():

        product = Product.objects.filter(id=product_id).first()

        if product:
            subtotal = product.price * quantity

            cart_items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal
            })

            total += subtotal

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


# REMOVE PRODUCT
def remove_from_cart(request, product_id):

    if request.method == 'POST':

        cart = request.session.get('cart', {})
        product_id = str(product_id)

        if product_id in cart:
            del cart[product_id]

        request.session['cart'] = cart

    return redirect('cart')


# UPDATE QUANTITY
def update_cart(request, product_id):

    if request.method == 'POST':

        cart = request.session.get('cart', {})
        product_id = str(product_id)

        product = get_object_or_404(Product, id=product_id)

        try:
            quantity = int(request.POST.get('quantity', 1))
        except (ValueError, TypeError):
            quantity = 1

        if quantity <= 0:
            cart.pop(product_id, None)

        elif quantity <= product.stock and product_id in cart:
            cart[product_id] = quantity

        request.session['cart'] = cart

    return redirect('cart')


# USER REGISTRATION
def register(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {
        'form': form
    })


# USER LOGIN
def user_login(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {
        'form': form
    })


# USER LOGOUT
@login_required
def user_logout(request):

    if request.method == 'POST':
        auth_logout(request)

    return redirect('home')


# PRODUCT DETAILS PAGE
def product_detail(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    return render(request, 'product_detail.html', {
        'product': product
    })


# CHECKOUT PAGE
@login_required
def checkout(request):

    cart_data = request.session.get('cart', {})

    if not cart_data:
        return redirect('cart')

    cart_items = []
    total = 0

    for product_id, quantity in cart_data.items():

        product = Product.objects.filter(id=product_id).first()

        if not product or quantity <= 0 or quantity > product.stock:
            return redirect('cart')

        subtotal = product.price * quantity

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

        total += subtotal

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', '').strip()
        postal_code = request.POST.get('postal_code', '').strip()

        if not all([full_name, email, address, city, postal_code]):
            return render(request, 'checkout.html', {
                'cart_items': cart_items,
                'total': total,
                'error': 'Please fill in all fields.'
            })

        with transaction.atomic():

            # Lock products and check stock again
            locked_products = {}

            for item in cart_items:

                product = Product.objects.select_for_update().get(
                    id=item['product'].id
                )

                if item['quantity'] > product.stock:
                    return redirect('cart')

                locked_products[product.id] = product

            # CREATE ORDER
            order = Order.objects.create(
                user=request.user,
                full_name=full_name,
                email=email,
                address=address,
                city=city,
                postal_code=postal_code,
                total_amount=total
            )

            # SAVE ORDER ITEMS AND UPDATE STOCK
            for item in cart_items:

                product = locked_products[item['product'].id]

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=item['quantity'],
                    price=product.price
                )

                product.stock -= item['quantity']
                product.save()

        request.session['cart'] = {}
        request.session['last_order_id'] = order.id

        return redirect('order_success')

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total
    })

# ORDER SUCCESS PAGE
@login_required
def order_success(request):
    order_id = request.session.get('last_order_id')

    if not order_id:
        return redirect('home')

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(request, 'order_success.html', {
        'order': order
    })

# CUSTOMER ORDER HISTORY
@login_required
def order_history(request):
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'order_history.html', {
        'orders': orders
    })
