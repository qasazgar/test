# Glowing Beauty Shop — فروشگاه زیبایی (جنگو + داکر)

سایت فارسی فروشگاه زیبایی **Glowing** با پنل ادمین و Docker.

## اجرا با Docker (پیشنهادی)

```bash
docker compose up --build
```

سپس باز کنید:

| آدرس | توضیح |
|------|--------|
| http://localhost:8000/ | **سایت اصلی** (فارسی + RTL) |
| http://localhost:8000/admin/ | پنل مدیریت |

**حساب ادمین:**
- نام کاربری: `admin`
- رمز عبور: `admin123`

توقف:
```bash
docker compose down
```

## اجرا بدون Docker

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## مدل‌های قابل مدیریت از پنل ادمین
- دسته‌بندی‌ها (Category)
- محصولات (Product)
- بنرهای تبلیغاتی (Banner)
- مشترکین خبرنامه
- پیام‌های تماس

## ساختار
```
├── Dockerfile
├── docker-compose.yml
├── manage.py
├── requirements.txt
├── glowing_shop/          # تنظیمات پروژه
└── shop/
    ├── models.py
    ├── admin.py
    ├── views.py
    └── templates/shop/home.html   # صفحه اصلی فارسی
```

زبان سایت و پنل ادمین: **فارسی**  
منطقه زمانی: Asia/Tehran
