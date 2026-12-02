# وبلاگ ساده با Django

این یک پروژه وبلاگ ساده است که با Django ساخته شده و کاملاً راست‌چین (RTL) و فارسی است.

## راه‌اندازی با Docker (پیشنهادی)

### پیش‌نیاز
- نصب بودن Docker و Docker Compose

### اجرا

```bash
# ساخت و اجرای کانتینر
docker compose up --build
```

سپس به آدرس زیر بروید:

- سایت: http://127.0.0.1:8000
- پنل مدیریت: http://127.0.0.1:8000/admin/

### ساخت کاربر ادمین (داخل کانتینر)

```bash
docker compose exec web python manage.py createsuperuser
```

### متوقف کردن

```bash
docker compose down
```

---

## نصب و راه‌اندازی بدون Docker

### ۱. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
```

### ۲. ساخت دیتابیس
```bash
python manage.py migrate
```

### ۳. ساخت کاربر ادمین
```bash
python manage.py createsuperuser
```

### ۴. اجرای سرور
```bash
python manage.py runserver
```

سپس به آدرس http://127.0.0.1:8000 بروید.

پنل مدیریت: http://127.0.0.1:8000/admin/

## ساختار پروژه
- `blog/` : اپلیکیشن اصلی وبلاگ
- `templates/` : قالب‌های HTML
- `mysite/` : تنظیمات اصلی پروژه
- `Dockerfile` و `docker-compose.yml` : برای اجرای پروژه با Docker
