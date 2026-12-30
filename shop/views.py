from django.shortcuts import render
from .models import Category, Product, Banner


def home(request):
    """صفحه اصلی فروشگاه Glowing"""
    categories = Category.objects.filter(is_active=True).order_by("order")
    products = Product.objects.filter(is_active=True).select_related("category")
    banners = Banner.objects.filter(is_active=True).order_by("order")

    context = {
        "categories": categories,
        "products": products,
        "banners": banners,
    }
    return render(request, "shop/home.html", context)
