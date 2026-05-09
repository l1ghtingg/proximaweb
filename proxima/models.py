from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название товара")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products',
        verbose_name="Категория"
    )
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    stock_quantity = models.PositiveIntegerField(default=0, verbose_name="Остаток на складе")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Изображение")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


class Specification(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='specifications')
    name = models.CharField(max_length=100, blank=True, null=True)
    value = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"product={self.product_id}, name={self.name}, value={self.value}"


class Request(models.Model):
    REQUEST_TYPES = [
        ('purchase', 'Заявка на покупку'),
        ('diagnosis', 'Диагностика/Ремонт'),
        ('consult', 'Консультация'),
    ]
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('processing', 'В обработке'),
        ('done', 'Выполнена'),
        ('rejected', 'Отклонена'),
    ]

    type = models.CharField(max_length=20, choices=REQUEST_TYPES, verbose_name="Тип заявки")
    customer_phone = models.CharField(max_length=20, verbose_name="Номер телефона")
    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Товар (если покупка)"
    )
    description = models.TextField(verbose_name="Описание проблемы или вопрос")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"{self.get_type_display()} - {self.customer_phone}"

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"