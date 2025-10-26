from django.shortcuts import render,redirect
from.forms import *
from app1.forms import CategoryForm
from app1.models import *

def category(request, pk=None):
    categories = Category.objects.all()
    products = None
    selected_category = None

    if pk:
        selected_category = Category.objects.get(category_id=pk)
        products = Products.objects.filter(category_id=selected_category)

    context = {
        'categories': categories,
        'selected_category': selected_category,
        'products': products,
    }
    return render(request, 'category.html', context)

def add_category(request):
    if request.method =="POST":
        form=CategoryForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form=CategoryForm()
    return render(request, 'add_category.html', {'form': form})
def home(request):
    return render(request, 'home.html')
def products_list(request):
    products = Products.objects.all()
    return render(request, 'products.html', {'products': products})

def add_product(request):
    if request.method=="POST":
        form=ProductForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form=ProductForm()
    return render(request, 'add_product.html', {'form': form})
def add_supplier(request):
    if request.method=="POST":
        form=SupplierForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=SupplierForm()
    return render(request, 'add_supplier.html', {'form': form})
def suppliers_list(request):
    sups = Suppliers.objects.all()
    return render(request, 'suppliers.html', {'sups': sups})
def add_order(request):
    if request.method=="POST":
        form=OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form=OrderForm()
    return render(request, 'add_order.html', {'form': form})
def order_list(request):
    orders = Orders.objects.all()
    return render(request, 'orders.html', {'orders': orders})
