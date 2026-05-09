from django.contrib import admin
from .models import Category, Product, Specification, Request


class SpecificationInline(admin.TabularInline):
    model = Specification
    extra = 0


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'stock_quantity')
    inlines = [SpecificationInline]


@admin.register(Specification)
class SpecificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'name', 'value')


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'type', 'customer_phone', 'product', 'status', 'created_at')