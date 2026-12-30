from django.contrib import admin
from django.urls import path
from shop.views import home

admin.site.site_header = "پنل مدیریت Glowing Beauty"
admin.site.site_title = "Glowing Admin"
admin.site.index_title = "مدیریت فروشگاه زیبایی و آرایشی"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
]
