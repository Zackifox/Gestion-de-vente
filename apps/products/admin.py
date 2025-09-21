# === apps/products/admin.py ===
from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'sku', 'created_by', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['name', 'sku']
