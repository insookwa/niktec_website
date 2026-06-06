from django.shortcuts import render, get_object_or_404
from .models import Product, Category


def product_list(request):
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.all()
    cat_slug = request.GET.get('category')
    search = request.GET.get('q')
    if cat_slug:
        products = products.filter(category__slug=cat_slug)
    if search:
        products = products.filter(name__icontains=search)
    context = {'products': products, 'categories': categories, 'active_cat': cat_slug, 'search': search}
    return render(request, 'shop/list.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related = Product.objects.filter(is_active=True, category=product.category).exclude(id=product.id)[:4]
    context = {'product': product, 'related': related}
    return render(request, 'shop/detail.html', context)


def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(is_active=True, category=category)
    categories = Category.objects.all()
    context = {'products': products, 'category': category, 'categories': categories}
    return render(request, 'shop/list.html', context)
