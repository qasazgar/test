from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    image = models.URLField(blank=True, null=True, verbose_name="تصویر")
    product_count = models.PositiveIntegerField(default=0, verbose_name="تعداد محصولات")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")
    is_active = models.BooleanField(default=True, verbose_name="فعال")

    class Meta:
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"
        ordering = ["order", "name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(models.Model):
    BADGE_CHOICES = [
        ("Sale", "حراج"),
        ("New", "جدید"),
        ("Hot", "پرفروش"),
        ("-28%", "تخفیف ۲۸٪"),
        ("", "بدون نشان"),
    ]

    name = models.CharField(max_length=200, verbose_name="نام محصول")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="دسته‌بندی",
    )
    description = models.TextField(
        blank=True,
        default="Formulated with cold-pressed botanicals and hyaluronic complexes to deeply hydrate, brighten, and restore skin radiance.",
        verbose_name="توضیحات",
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت")
    old_price = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="قیمت قبلی"
    )
    badge = models.CharField(
        max_length=20, choices=BADGE_CHOICES, blank=True, default="", verbose_name="نشان"
    )
    rating = models.PositiveSmallIntegerField(
        default=5, choices=[(i, str(i)) for i in range(1, 6)], verbose_name="امتیاز"
    )
    image = models.URLField(verbose_name="آدرس تصویر")
    is_active = models.BooleanField(default=True, verbose_name="فعال / موجود")
    is_bestseller = models.BooleanField(default=False, verbose_name="پرفروش")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="آخرین بروزرسانی")

    class Meta:
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return int(((self.old_price - self.price) / self.old_price) * 100)
        return 0


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name="ایمیل")
    subscribed_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ عضویت")
    is_active = models.BooleanField(default=True, verbose_name="فعال")

    class Meta:
        verbose_name = "مشترک خبرنامه"
        verbose_name_plural = "مشترکان خبرنامه"
        ordering = ["-subscribed_at"]

    def __str__(self):
        return self.email


class ContactMessage(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل")
    subject = models.CharField(max_length=200, blank=True, verbose_name="موضوع")
    message = models.TextField(verbose_name="پیام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")
    is_read = models.BooleanField(default=False, verbose_name="خوانده شده")

    class Meta:
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject or 'بدون موضوع'}"


class Banner(models.Model):
    """بنرهای تبلیغاتی صفحه اصلی"""
    title = models.CharField(max_length=150, verbose_name="عنوان")
    subtitle = models.CharField(max_length=200, blank=True, verbose_name="زیرعنوان")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    image = models.URLField(verbose_name="آدرس تصویر")
    button_text = models.CharField(max_length=50, default="Shop Now", verbose_name="متن دکمه")
    button_link = models.CharField(max_length=200, default="#bestsellers", verbose_name="لینک دکمه")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")
    is_active = models.BooleanField(default=True, verbose_name="فعال")

    class Meta:
        verbose_name = "بنر تبلیغاتی"
        verbose_name_plural = "بنرهای تبلیغاتی"
        ordering = ["order"]

    def __str__(self):
        return self.title
