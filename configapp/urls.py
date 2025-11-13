from .views import *
from django.urls import path

urlpatterns = [
    path('', user_login, name='login'),
    path('logout/' , user_login , name='logout'),
    path('product/',  product1, name='product'),  
    path('savat/', Savat_products , name='Savat_products'),
    path('Savatga_add/<int:product_id>/' , Savatga_add, name='Savatga_add'),
    path('savat_delete/<int:id>/' , savat_delete , name='savat_delete'),
    path('admin1/' , admin1 , name='admin1'),
    path('category_add/' , category_add , name='category_add'),
    path('product_add/' , product_add , name='product_add'),
    path('user_add/' ,user_add , name='user_add'),
    path('category_delete/<int:pk>/', category_delete, name='category_delete'),
    path('user_delete/<int:pk>/' , user_delete , name='user_delete'),
    path('product_delete/<int:pk>/', product_delete , name='product_delete'),
    path('Savat_minus/<int:product_id>/', Savat_minus, name='Savat_minus'),
    path('Savat_plus/<int:product_id>/', Savat_plus, name='Savat_plus'),
]