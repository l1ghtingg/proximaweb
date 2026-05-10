from django.urls import path
from . import views

urlpatterns = [
    path('', views.startpage, name='home'),
    path('catalog/', views.catalog, name='catalog'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
    path('cart/checkout/', views.cart_checkout, name='cart_checkout'),
    path('cart/success/', views.cart_success, name='cart_success'),
    path('diagnostics/', views.diagnostics, name='diagnostics'),
    path('contacts', views.contacts, name='contacts'),
    path("psu-calculator/", views.psu_calculator, name="psu_calculator"),
]
