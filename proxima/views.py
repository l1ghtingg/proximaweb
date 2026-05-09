from django.shortcuts import render
from django.views.generic import DetailView
from .models import Product, Category


def startpage(request):
    products = Product.objects.all().order_by('-id')[:3]
    return render(request, 'startpage.html', {'products': products})


def catalog(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    query = request.GET.get('q')
    category_id = request.GET.get('category')
    sort = request.GET.get('sort')

    if query:
        products = products.filter(name__icontains=query)

    if category_id:
        products = products.filter(category_id=category_id)

    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'name':
        products = products.order_by('name')
    elif sort == 'stock':
        products = products.order_by('-stock_quantity')
    else:
        products = products.order_by('-id')

    context = {
        'products': products,
        'categories': categories,
        'selected_category': category_id,
        'query': query,
        'sort': sort,
    }
    return render(request, 'catalog.html', context)


class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'