
import os
import json
import base64
import environ
import dj_database_url

from pathlib import Path
from email.headerregistry import Address

from django.templatetags.static import static
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _


BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()
environ.Env.read_env(BASE_DIR / '.env')

cloud_platform = os.environ.setdefault('CLOUD_PLATFORM', '')

# Security
DEBUG = bool(int(env('DEBUG')))

if DEBUG:
    SECRET_KEY = env.get_value(
        'SECRET_KEY',
        default='django-insecure-ksgg^#ftx9*t8rh0e*y+j=g1m&&i8(-3nh*tm(at@s7^#j_8g1mnn'
    )
else:
    SECRET_KEY = env('PORD_SECRET_KEY')

if DEBUG:
    ALLOWED_HOSTS = ['localhost', '127.0.0.1']
else:
    ALLOWED_HOSTS = env('ALLOWED_HOSTS').replace(' ', '').split(',')

if not DEBUG:
    CORS_ALLOWED_ORIGINS = env('ALLOWED_CORS').replace(' ', '').split(',')
    CORS_ORIGIN_WHITELIST = CORS_ALLOWED_ORIGINS
    CSRF_TRUSTED_ORIGINS = CORS_ALLOWED_ORIGINS

PROJECT_TITLE = 'Project'

if DEBUG:
    DOMAIN = 'http://localhost:8000'
else:
    DOMAIN = env('DOMAIN')


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'django.contrib.sites',
    'django.contrib.sitemaps',

    # Third party
    'tailwind',
    'corsheaders',
    'django_browser_reload',

    'styling',

    # First party
    'user',
    'blog',
    'inquiry',
]

SITE_ID = 1

ANALYTICS_TAG_ID = env('GOOGLE_ANALYTICS')

AUTH_USER_MODEL = 'user.User'

LOGIN_REDIRECT_URL = '/'

TAILWIND_APP_NAME = 'styling'

INTERNAL_IPS = [
    '127.0.0.1',
]


# Middleware

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',

    'django_browser_reload.middleware.BrowserReloadMiddleware',
    'django_ratelimit.middleware.RatelimitMiddleware',
]

ROOT_URLCONF = 'project.urls'


# Email

if DEBUG:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
else:
    pass
    # Production email settings can be configured here.


# Templates

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            BASE_DIR.joinpath('templates'),
            BASE_DIR.joinpath('templates', 'html'),
            BASE_DIR.joinpath('templates', 'html', 'error'),
        ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
            'libraries': {
                'custom_tags': 'project.templatetags.custom_tags',
            },
        },
    },
]

WSGI_APPLICATION = 'project.wsgi.application'


# Database

if DEBUG:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
            'OPTIONS': {
                'timeout': 20,
            },
        }
    }
else:
    DATABASES = {
        'default': dj_database_url.config(
            default=env('POSTGRES_URL')
        ),
    }
    DATABASES['default']['ENGINE'] = (
        'django.db.backends.postgresql_psycopg2'
    )


# Password validation

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files

STATIC_URL = '/static/'

STATIC_ROOT = BASE_DIR.joinpath('staticfiles', 'static')

STATICFILES_DIRS = [
    BASE_DIR.joinpath('templates'),
    BASE_DIR.joinpath('templates', 'assets'),
]

# WhiteNoise static files storage
STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',
    },
}

WHITENOISE_MANIFEST_STRICT = False


# Media files
# Uploaded files are stored locally on the server.

MEDIA_URL = '/media/'

MEDIA_ROOT = BASE_DIR.joinpath('media')

if DEBUG:
    MEDIA_DOMAIN = 'http://localhost:8000'


# Default primary key field type

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Logging

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'filters': {
        'require_debug_false': {
            '()': 'django.utils.log.RequireDebugFalse'
        }
    },
    'formatters': {
        'verbose': {
            'format': '[contactor] %(levelname)s %(asctime)s %(message)s'
        },
    },
    'handlers': {
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
        },
        'celery': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
        },
        'mail_admins': {
            'level': 'WARNING',
            'filters': ['require_debug_false'],
            'class': 'django.utils.log.AdminEmailHandler',
        },
    },
    'loggers': {
        '': {
            'handlers': ['console', 'mail_admins', 'celery'],
            'level': 'DEBUG',
            'propagate': False,
        },
    }
}
