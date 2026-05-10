from django import forms
from .models import Request, Product


class PurchaseRequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['customer_phone', 'product', 'description']
        widgets = {
            'customer_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Например: +7 (999) 123-45-67'
            }),
            'product': forms.Select(attrs={
                'class': 'form-select'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Напишите, что хотите заказать'
            }),
        }
        labels = {
            'customer_phone': 'Номер телефона',
            'product': 'Товар',
            'description': 'Комментарий',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].queryset = Product.objects.all()

CPU_CHOICES = [
    ("i3_12100", "Intel Core i3-12100"),
    ("i3_13100", "Intel Core i3-13100"),
    ("i5_12400", "Intel Core i5-12400"),
    ("i5_13400", "Intel Core i5-13400"),
    ("i5_13600k", "Intel Core i5-13600K"),
    ("i7_12700", "Intel Core i7-12700"),
    ("i7_13700k", "Intel Core i7-13700K"),
    ("i9_12900k", "Intel Core i9-12900K"),
    ("r3_4100", "AMD Ryzen 3 4100"),
    ("r5_5600", "AMD Ryzen 5 5600"),
    ("r5_7600", "AMD Ryzen 5 7600"),
    ("r5_7500f", "AMD Ryzen 5 7500F"),
    ("r7_5700x", "AMD Ryzen 7 5700X"),
    ("r7_7700", "AMD Ryzen 7 7700"),
    ("r9_7900x", "AMD Ryzen 9 7900X"),
]

GPU_CHOICES = [
    ("arc_a380", "Intel Arc A380"),
    ("gtx_1650", "NVIDIA GTX 1650"),
    ("gtx_1660s", "NVIDIA GTX 1660 Super"),
    ("rtx_3050", "NVIDIA RTX 3050"),
    ("rtx_3060", "NVIDIA RTX 3060"),
    ("rtx_4060", "NVIDIA RTX 4060"),
    ("rtx_4060ti", "NVIDIA RTX 4060 Ti"),
    ("rtx_4070", "NVIDIA RTX 4070"),
    ("rtx_4070s", "NVIDIA RTX 4070 Super"),
    ("rtx_4080", "NVIDIA RTX 4080"),
    ("rx_6400", "AMD Radeon RX 6400"),
    ("rx_6500xt", "AMD Radeon RX 6500 XT"),
    ("rx_6600", "AMD Radeon RX 6600"),
    ("rx_7600", "AMD Radeon RX 7600"),
    ("rx_7800xt", "AMD Radeon RX 7800 XT"),
]

class PsuCalculatorForm(forms.Form):
    cpu = forms.ChoiceField(choices=CPU_CHOICES, label="Процессор")
    gpu = forms.ChoiceField(choices=GPU_CHOICES, label="Видеокарта")
    ssd_count = forms.IntegerField(min_value=0, initial=1, label="Количество SSD/HDD")
    ram_count = forms.IntegerField(min_value=1, initial=2, label="Количество модулей ОЗУ")
    fan_count = forms.IntegerField(min_value=0, initial=2, label="Количество вентиляторов")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})
        self.fields["cpu"].widget.attrs.update({"class": "form-select"})
        self.fields["gpu"].widget.attrs.update({"class": "form-select"})

class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['customer_phone', 'description']
        widgets = {
            'customer_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Например: +7 (999) 123-45-67'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Опишите проблему или вопрос'
            }),
        }
        labels = {
            'customer_phone': 'Номер телефона',
            'description': 'Описание',
        }