
from django.urls import path
from . import views

urlpatterns = [

    # HOME
    path('', views.home, name='home'),

    # PRODUCT DETAILS
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),

    # SHOPPING CART
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('update-cart/<int:product_id>/', views.update_cart, name='update_cart'),

    # CHECKOUT
    path('checkout/', views.checkout, name='checkout'),

    # ORDER SUCCESS
    path('order-success/', views.order_success, name='order_success'),

    # MY ORDERS
    path('my-orders/', views.order_history, name='order_history'),

    # USER AUTHENTICATION
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

]
