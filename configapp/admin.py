from django.contrib import admin

# Register your models here.

from .models import *

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_id', 'category_name', 'desciption', 'picture')
    list_display_links = ('category_name',)
    search_fields = ('category_name', 'desciption')


class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_id', 'product_name', 'category', 'discontinued')
    list_display_links = ('product_name',)               
    search_fields = ('product_name', 'supplier__company_name')  
    list_editable = ('discontinued',)     

class SavatAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'is_purchased', 'created_at')
    list_filter = ('is_purchased', 'created_at')

admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Savat , SavatAdmin)