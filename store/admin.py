
from django.contrib import admin
from .models import Product, Order, OrderItem


# PRODUCT MANAGEMENT
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'price',
        'stock',
        'created_at',
    )

    list_filter = ('category',)
    search_fields = ('name', 'category')


# ORDER ITEMS INSIDE CUSTOMER ORDERS
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


# CUSTOMER ORDER MANAGEMENT
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'user',
        'total_amount',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')
    search_fields = (
        'full_name',
        'email',
        'user__username',
    )

    readonly_fields = ('created_at',)
    inlines = [OrderItemInline]
