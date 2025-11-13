from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=100)
    desciption = models.TextField(blank=True, null=True)
    picture = models.ImageField(upload_to='categories/', blank=True, null=True)

    def __str__(self):
        return self.category_name 
    
    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categorys'
        ordering = ['category_name']

class Product(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=100)
    category = models.ForeignKey(Category , on_delete=models.CASCADE)
    quantity_per_unit = models.CharField(max_length=50 , blank=True , null=True)
    unit_price = models.DecimalField(max_digits=10 , decimal_places=2)
    units_on_order = models.IntegerField(default=0)
    units_in_stock = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=0)
    discontinued = models.BooleanField(default=False)

    def __str__(self):
        return self.product_name
    
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['product_name']


class Savat(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='savatcha')
    product = models.ForeignKey('Product', on_delete=models.CASCADE, related_name='savatcha')
    is_purchased = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    count = models.PositiveIntegerField(default=1)
    summa = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        self.summa = self.product.unit_price * self.count
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.product_name} ({self.count} dona)"