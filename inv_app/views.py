from django.shortcuts import render, redirect

from .forms import ProductForm
from .models import Product

# Create your views here.

# Home View
def home_view(request):
	return render(request, 'products/index.html')

# List View
def product_list_view(request):
	products = Product.objects.all()

	return render(request, 'products/list.html', {'products': products})

# Create View
def product_create_view(request):
	form = ProductForm()

	if request.method == 'POST':
		form = ProductForm(request.POST)

		if form.is_valid():
			form.save();
			return redirect('products_list')
	
	return render(request, 'products/form.html', {'form': form})

# Update View
def product_update_view(request, product_id):
	product = Product.objects.get(product_id=product_id)

	form = ProductForm()

	if request.method == 'POST':
		form = ProductForm(request.POST, instance=product)

		if form.is_valid():
			form.save()
			return redirect('products_list')
		
	return render(request, 'products/form.html', {'form': form})

# Delete View
def product_delete_view(request, product_id):
	product = Product.objects.get(product_id=product_id)

	if request.method ==   'POST':
		product.delete()
		return redirect('products_list')

	return render(request, 'products/delete_confirm.html', {'product': product})