from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, NewsletterSubscriber, ContactMessage, Banner


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "product_count", "order", "is_active", "image_preview")
    list_editable = ("order", "is_active", "product_count")
    list_filter = ("is_active",)
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("order", "name")

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:50px;height:50px;object-fit:cover;border-radius:8px;" />',
                obj.image,
            )
        return "-"
    image_preview.short_description = "تصویر"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "image_preview",
        "name",
        "category",
        "price",
        "old_price",
        "badge",
        "rating",
        "is_active",
        "is_bestseller",
        "created_at",
    )
    list_filter = ("category", "badge", "is_active", "is_bestseller", "rating")
    search_fields = ("name", "description")
    list_editable = ("price", "is_active", "is_bestseller", "badge")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at", "image_preview_large")
    list_per_page = 20
    date_hierarchy = "created_at"

    fieldsets = (
        ("اطلاعات اصلی", {
            "fields": ("name", "slug", "category", "description")
        }),
        ("قیمت و نشان", {
            "fields": ("price", "old_price", "badge", "rating")
        }),
        ("تصویر و وضعیت", {
            "fields": ("image", "image_preview_large", "is_active", "is_bestseller")
        }),
        ("زمان‌ها", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",)
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:60px;height:70px;object-fit:cover;border-radius:8px;" />',
                obj.image,
            )
        return "-"
    image_preview.short_description = "تصویر"

    def image_preview_large(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width:300px;border-radius:12px;" />',
                obj.image,
            )
        return "-"
    image_preview_large.short_description = "پیش‌نمایش تصویر"


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "subscribed_at", "is_active")
    list_filter = ("is_active", "subscribed_at")
    search_fields = ("email",)
    list_editable = ("is_active",)
    date_hierarchy = "subscribed_at"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    list_editable = ("is_read",)
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle", "order", "is_active", "image_preview")
    list_editable = ("order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "subtitle")
    ordering = ("order",)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:80px;height:50px;object-fit:cover;border-radius:6px;" />',
                obj.image,
            )
        return "-"
    image_preview.short_description = "تصویر"
