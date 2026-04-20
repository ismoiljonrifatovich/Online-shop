from django.urls import path
from .views import (
    ProductListAPIView,
    ProductCreateAPIView,
    ProductsRetrieveUpdateDestroyAPIView,
    CategoryListAPIView
)

urlpatterns = [
    path('GET/products/', ProductListAPIView.as_view(), name='product-list'),
    path('PUT/products/create/', ProductCreateAPIView.as_view(), name='product-create'),
    path('DELETE/products/<int:pk>/', ProductsRetrieveUpdateDestroyAPIView.as_view(), name='product-detail'),
    path('GET/categories/', CategoryListAPIView.as_view(), name='category-list'),
]