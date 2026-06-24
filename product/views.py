from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .Serializers import ProductSerializer
from django.shortcuts import render

class ProductList(APIView):
    def get(self, request):

        category = request.GET.get("category")
        cursor = request.GET.get("cursor")

        queryset = Product.objects.all().order_by("-id")

        if category:
            queryset = queryset.filter(category=category)

        if cursor:
            queryset = queryset.filter(id__lt=cursor)

        products = queryset[:20]

        serializer = ProductSerializer(products, many=True)

        next_cursor = None

        if products:
            next_cursor = products[len(products)-1].id

        return Response({
        "count": queryset.count(),
        "next_cursor": next_cursor,
        "results": serializer.data
    })



def products_page(request):
    return render(request, "products.html")