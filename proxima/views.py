from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, Request
from django import forms
from .models import Request, Product
from .cart import Cart
from .forms import PsuCalculatorForm, PurchaseRequestForm, ServiceRequestForm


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


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart.html', {'cart': cart})


def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product)
    return redirect('cart_detail')


def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')

def cart_checkout(request):
    cart = Cart(request)

    if request.method == 'POST':
        customer_phone = request.POST.get('customer_phone')
        description = request.POST.get('description', '')

        if len(cart) > 0 and customer_phone:
            order_text = []
            for item in cart:
                order_text.append(f"{item['product'].name} x {item['quantity']}")
            full_description = "Товары в корзине:\n" + "\n".join(order_text)
            if description:
                full_description += f"\n\nКомментарий:\n{description}"

            Request.objects.create(
                type='purchase',
                customer_phone=customer_phone,
                description=full_description,
                status='new'
            )
            cart.clear()
            return redirect('cart_success')

    return redirect('cart_detail')


def cart_success(request):
    return render(request, 'cart_success.html')

def diagnostics(request):
    if request.method == 'POST':
        form = ServiceRequestForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.type = 'diagnosis'
            obj.status = 'new'
            obj.save()
            return redirect('diagnostics')
    else:
        form = ServiceRequestForm()

    return render(request, 'diagnostics.html', {'form': form})

def contacts(request):
    if request.method == 'POST':
        form = ServiceRequestForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.type = 'consult'
            obj.status = 'new'
            obj.save()
            return redirect('contacts')
    else:
        form = ServiceRequestForm()

    return render(request, 'contacts.html', {'form': form})
CPU_POWER = {
    "i3_12100": 60,
    "i3_13100": 60,
    "i5_12400": 65,
    "i5_13400": 65,
    "i5_13600k": 125,
    "i7_12700": 125,
    "i7_13700k": 125,
    "i9_12900k": 150,
    "r3_4100": 65,
    "r5_5600": 65,
    "r5_7600": 65,
    "r5_7500f": 65,
    "r7_5700x": 65,
    "r7_7700": 65,
    "r9_7900x": 170,
}

GPU_POWER = {
    "arc_a380": 75,
    "gtx_1650": 75,
    "gtx_1660s": 125,
    "rtx_3050": 130,
    "rtx_3060": 170,
    "rtx_4060": 115,
    "rtx_4060ti": 165,
    "rtx_4070": 200,
    "rtx_4070s": 220,
    "rtx_4080": 320,
    "rx_6400": 53,
    "rx_6500xt": 107,
    "rx_6600": 132,
    "rx_7600": 165,
    "rx_7800xt": 263,
}

def psu_calculator(request):
    form = PsuCalculatorForm(request.POST or None)
    result = None

    if request.method == "POST" and form.is_valid():
        cpu = form.cleaned_data["cpu"]
        gpu = form.cleaned_data["gpu"]
        ssd_count = form.cleaned_data["ssd_count"]
        ram_count = form.cleaned_data["ram_count"]
        fan_count = form.cleaned_data["fan_count"]

        total = 0
        total += CPU_POWER[cpu]
        total += GPU_POWER[gpu]
        total += ssd_count * 8
        total += ram_count * 5
        total += fan_count * 3

        total_with_reserve = int(total * 1.25)
        recommended = ((total_with_reserve + 49) // 50) * 50

        result = {
            "base": total,
            "with_reserve": total_with_reserve,
            "recommended": recommended,
        }

    return render(request, "psu_calculator.html", {"form": form, "result": result})

class DiagnosticRequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['type', 'customer_phone', 'description']
        widgets = {
            'type': forms.Select(attrs={'class': 'form-select'}),
            'customer_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Например: +7 (999) 123-45-67'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Опишите проблему'
            }),
        }
        labels = {
            'type': 'Тип обращения',
            'customer_phone': 'Номер телефона',
            'description': 'Описание',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['type'].choices = [
            ('diagnosis', 'Диагностика/Ремонт'),
            ('consult', 'Консультация'),
        ]