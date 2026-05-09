from django.urls import path
from . import views

urlpatterns = [
    path('', views.startpage, name='home'),
    path('catalog/', views.catalog, name='catalog'),
    path('catalog/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
]