from django.contrib import admin
from .models import Product, Categories, ProductImage
from django.utils.html import format_html


class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'in_stock', 'price', 'image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html("<img src='{}' width='50' />", obj.image.url)
        else:
            return "Nema slike"

    def in_stock(self, obj):
        return "YES" if obj.amount else "NO"





# Register your models here.
admin.site.register(Product, ProductAdmin)
admin.site.register(Categories)
admin.site.register(ProductImage)
