# Django project + PersianTemplate

قالب فارسی به پروژه Django اضافه شده، بدون تغییر در `mysite/settings.py`، `docker-compose.yml` و `requirements.txt`.

## اجرا با Docker
```bash
docker compose up --build
```
سایت: http://127.0.0.1:8000

## مسیرها
- `/` صفحه اصلی قالب
- `/login/` ورود با حساب Django
- `/register/` ثبت‌نام کاربر
- `/dashboard/` داشبورد (نیازمند ورود)
- `/logout/` خروج
- `/blog/` صفحه وبلاگ
- `/admin/` پنل مدیریت

## نکته
برای انتشار روی سرور، مقادیر امنیتی مانند `SECRET_KEY` و `DEBUG` و `ALLOWED_HOSTS` باید جداگانه و متناسب با محیط Production امن‌سازی شوند. در این نسخه تنظیمات موجود عمداً تغییر داده نشده‌اند.
