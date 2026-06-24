from django.urls import path
from .views import ProductList,products_page

urlpatterns = [
    path("products/", ProductList.as_view()),
    path("", products_page),
]