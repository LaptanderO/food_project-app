
from django.contrib import admin
from .models import Category, Manufacturer, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Manufacturer)
class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'country', 'email')
    search_fields = ('name', 'country')
    list_filter = ('country',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'price',
        'quantity',
        'expiration_date',
        'category',
        'manufacturer',
        'is_available',
    )

    list_filter = (
        'category',
        'manufacturer',
        'is_available',
        'expiration_date',
    )

    search_fields = (
        'name',
        'description',
        'category__name',
        'manufacturer__name',
    )

    list_editable = ('price', 'quantity', 'is_available')
    date_hierarchy = 'expiration_date'
    list_per_page = 20
