from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ProductForm
# Create your views here.

def products(request):
    products = Product.objects.all()
    return render(request, 'products/products.html', {'products': products})

def product_details(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'products/products_details.html', {'product': product})

def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "products/products_details.html", {"product": form.instance})
    else:
            form = ProductForm()
    return render(request, "products/product_form.html", {"form": form})

def product_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
         form = ProductForm(request.POST, instance=product)
         if form.is_valid():
              form.save()
              return render(request, "products/products_details.html", {"product": form.instance})
    else:
         form = ProductForm(instance=product)
    return render(request, "products/product_form.html", {"form": form})
     
def product_delete(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect("products")



