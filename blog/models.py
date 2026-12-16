from django.db import models
from django.utils import timezone


class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان')
    content = models.TextField(verbose_name='محتوا')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='تاریخ ایجاد')
    published = models.BooleanField(default=True, verbose_name='منتشر شده')

    class Meta:
        verbose_name = 'پست'
        verbose_name_plural = 'پست‌ها'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
