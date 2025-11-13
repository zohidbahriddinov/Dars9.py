# Create your views here.
from django.shortcuts import render, redirect , get_object_or_404
from django.contrib.auth import  login
from django.contrib import messages
from .forms import *


def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_superuser:
                return redirect('admin1')
            else:
                return redirect('product')
        else:
            messages.error(request, 'Login yoki parol noto‘g‘ri!')
            return redirect('login')  
    else:
        form = UserLoginForm()
    return render(request, 'login.html', {'form': form})

def product1(request):
    pro = Product.objects.all()
    return render(request, 'Product.html', {'product': pro})

def Savat_products(request):
    user = request.user
    if not user.is_authenticated:
        return redirect('login') 

    cart_items = Savat.objects.filter(user=user, is_purchased=False)

    return render(request, 'Savat.html', {'cart_items': cart_items})

def Savatga_add(request, product_id):
    user = request.user
    product = get_object_or_404(Product, product_id=product_id)

    cart_item, created = Savat.objects.get_or_create(
        user=user,
        product=product,
        defaults={'count': 1, 'is_purchased': False}
    )

    if not created:
        cart_item.count += 1

    cart_item.summa = cart_item.product.unit_price * cart_item.count
    cart_item.save()

    messages.success(request, f"{product.product_name} savatga qo‘shildi!")
    return redirect('product')

def Savat_plus(request, product_id):
    user = request.user
    product = get_object_or_404(Product, product_id=product_id)
    cart_item = get_object_or_404(Savat, user=user, product=product)

    cart_item.count += 1
    cart_item.summa = cart_item.product.unit_price * cart_item.count
    cart_item.save()

    messages.success(request, "Mahsulot soni 1 taga oshirildi ✅")
    return redirect('Savat_products')


def Savat_minus(request, product_id):
    user = request.user
    product = get_object_or_404(Product, product_id=product_id)
    cart_item = get_object_or_404(Savat, user=user, product=product)

    if cart_item.count > 1:
        cart_item.count -= 1
        cart_item.summa = cart_item.product.unit_price * cart_item.count
        cart_item.save()
        messages.success(request, "Mahsulot soni 1 taga kamaytirildi ❗")
    else:
        cart_item.delete()
        messages.success(request, "Mahsulot savatdan o‘chirildi 🗑️")

    return redirect('Savat_products')


def savat_delete(request, id):
    item = get_object_or_404(Savat, id=id, user=request.user)
    product_name = item.product.product_name
    item.delete()
    messages.success(request, f"{product_name} savatdan o‘chirildi 🗑️")
    return redirect('Savat_products')

def admin1(request):
    cat = Category.objects.all()
    pro = Product.objects.all()
    user = User.objects.all()
    return render(request , 'admin.html' , {
        'categoryies':cat,
        'products' : pro,
        'users': user
    })


def category_add(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            Category.objects.create(**form.cleaned_data)
            return redirect('admin1')
    else:
        form = CategoryForm()
    
    return render(request, 'Category_add_news.html', {'form': form})


def product_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            Product.objects.create(**form.cleaned_data)
            return redirect('admin1')
    else:
        form = ProductForm()

    return render(request, 'Product_add_news.html', {'form': form})

def user_add(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        User.objects.create_user(username=username, email=email, password=password)
        return redirect('admin1')  
    return render(request, 'user_add.html')


def category_delete(request , pk):
    cat = get_object_or_404(Category , pk = pk)
    cat.delete()
    return redirect('admin1')

def product_delete(request , pk):
    pro = get_object_or_404(Product , pk = pk)
    pro.delete()
    return redirect('admin1')


def user_delete(request , pk):
    us = get_object_or_404(User , pk = pk)
    us.delete()
    return redirect('admin1')