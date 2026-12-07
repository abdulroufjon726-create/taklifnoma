"""
Django settings for the Taklifnoma (online invitation) project.
"""
import os
from pathlib import Path

from corsheaders.defaults import default_headers

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY",
    "django-insecure-dev-key-change-me-in-production-9f2a1c",
)

# Productionda Render'da DJANGO_DEBUG=0 qo'ying (collectstatic qo'shilgandan keyin).
DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"

# Render/Vercel uchun vergul bilan ajratilgan ro'yxat: "example.com,example2.com"
ALLOWED_HOSTS = [
    h.strip()
    for h in os.environ.get("DJANGO_ALLOWED_HOSTS", "*").split(",")
    if h.strip()
]

# Render health-check va loglar uchun aniq ko'rinadigan xatoliklar
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "simple": {"format": "{levelname} {asctime} {name}: {message}", "style": "{"},
    },
    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "simple"},
    },
    "root": {
        "handlers": ["console"],
        "level": os.environ.get("DJANGO_LOG_LEVEL", "INFO"),
    },
    "loggers": {
        "django.request": {"handlers": ["console"], "level": "ERROR", "propagate": False},
        "django.db.backends": {
            "handlers": ["console"],
            "level": os.environ.get("DJANGO_DB_LOG_LEVEL", "WARNING"),
        },
    },
}

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "corsheaders",
    "accounts",
    "invitations",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "config.csp_middleware.ContentSecurityPolicyMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# DATABASE_URL (Render/Neon Postgres) berilsa — faqat Postgres ishlatiladi,
# bo'lmasa (lokal ishlab chiqishda) SQLite.
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()

if DATABASE_URL.startswith(("postgres://", "postgresql://")):
    from urllib.parse import parse_qs, unquote, urlparse

    _db = urlparse(DATABASE_URL)
    _query = parse_qs(_db.query)
    # sslmode'ni majburan "require" qilmaymiz: Tailscale/GOST orqali ulangan
    # lokal Postgres SSL'ni qo'llab-quvvatlamasligi mumkin (psycopg'ning
    # "prefer"i: imkon bo'lsa SSL, bo'lmasa oddiy ulanish).
    # Agar URL'da ?sslmode=... berilgan bo'lsa — aynan o'shanisi ishlatiladi.
    _db_options = {}
    if "sslmode" in _query and _query["sslmode"]:
        _db_options["sslmode"] = _query["sslmode"][0]
    elif _db.hostname not in ("127.0.0.1", "localhost", "::1", None):
        _db_options["sslmode"] = "require"
    # Osilib qolmasin: baza yopiq bo'lsa health-check ~10 soniyada javob beradi
    try:
        _db_options["connect_timeout"] = max(1, int(os.environ.get("DJANGO_DB_CONNECT_TIMEOUT", "10")))
    except ValueError:
        _db_options["connect_timeout"] = 10

    _pg = {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": unquote(_db.path.lstrip("/")),
        "USER": unquote(_db.username or ""),
        "PASSWORD": unquote(_db.password or ""),
        "HOST": _db.hostname or "",
        "PORT": str(_db.port or 5432),
        # Ulanishni 10 daqiqa ochiq ushlaymiz: Tailscale orqali har yangi
        # ulanish ~0.6s turadi, keep-alive ping'lar orasida baza uyg'oq bo'lsa
        # so'rovlar shu tayyor ulanishdan ketadi. CONN_HEALTH_CHECKS eskirgan
        # ulanishni so'rov oldidan tashlab yuboradi, shuning uchun 500 bo'lmaydi.
        "CONN_MAX_AGE": 600,
        # Telefon/Tailscale uzilib qolsa, eskirgan ulanish 500 xato bermasligi
        # uchun har so'rov oldidan ulanish tirikligi tekshiriladi (Django 4.1+).
        "CONN_HEALTH_CHECKS": True,
        "OPTIONS": _db_options,
    }
    # MUHIM: boshqa bazaga (SQLite'ga) jimgina o'tish yo'q.
    # Postgres bo'lmasa ilova ishlamaydi va /api/health/ 503 qaytaradi —
    # shunda deploy'da darhol ko'rinadi va taklifnomalar yo'qolmaydi.
    DATABASES = {"default": _pg}
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

# Render kabi proxy ortida HTTPS'ni to'g'ri aniqlash uchun
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = "uz"
TIME_ZONE = "Asia/Tashkent"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---- Google bilan kirish -------------------------------------------------
# Google Cloud Console → APIs & Services → Credentials → OAuth client (Web).
# Authorized redirect URI: https://<backend>/api/auth/google/callback/
GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "").strip()
GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET", "").strip()
GOOGLE_REDIRECT_URI = os.environ.get("GOOGLE_REDIRECT_URI", "").strip()
# Login tugagach qaytadigan frontend manzili (Vercel domeni).
# Bo'sh bo'lsa — Google qaytish manzili brauzer yuborgan (tekshirilgan) origin'dan
# olinadi, shuning uchun prod'da localhost'ga qaytib qolmaydi.
FRONTEND_URL = os.environ.get("FRONTEND_URL", "").strip()

# ---- Email (tasdiqlash) -------------------------------------------------
# Lokal dev'da konsol backend emailni terminalga chiqaradi (havola ko'rinadi).
# Prod'da SMTP env'lar orqali sozlanadi.
EMAIL_BACKEND = os.environ.get(
    "EMAIL_BACKEND",
    "django.core.mail.backends.console.EmailBackend" if DEBUG else "django.core.mail.backends.smtp.EmailBackend",
)
DEFAULT_FROM_EMAIL = os.environ.get("DEFAULT_FROM_EMAIL", "noreply@taklifnoma.uz")
EMAIL_HOST = os.environ.get("EMAIL_HOST", "")
EMAIL_PORT = int(os.environ.get("EMAIL_PORT", "587") or 587)
EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = os.environ.get("EMAIL_USE_TLS", "1") == "1"
EMAIL_USE_SSL = os.environ.get("EMAIL_USE_SSL", "0") == "1"

# ---------------------------------------------------------------------------
# CORS (Vite dev server runs on another port during development)
# ---------------------------------------------------------------------------
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]
# Vercel domenlari: DJANGO_CORS_ORIGINS="https://app.vercel.app,https://..." (vergul bilan)
_extra_origins = [
    o.strip().rstrip("/")
    for o in os.environ.get("DJANGO_CORS_ORIGINS", "").split(",")
    if o.strip()
]
CORS_ALLOWED_ORIGINS += _extra_origins
# X-Edit-Key — taklifnomani parolsiz tahrirlash kaliti. Brauzer PATCH/DELETE
# oldidan preflight yuboradi; bu sarlavha ruxsat etilmasa so'rov CORS'da
# bloklanadi va foydalanuvchi "Serverga ulanib bo'lmadi" xatosini ko'radi.
CORS_ALLOW_HEADERS = (*default_headers, "x-edit-key", "x-keep-warm")
CSRF_TRUSTED_ORIGINS = list(_extra_origins) + ["https://taklifnoma-1.onrender.com"]
# Aniq domen kiritilmagan bo'lsa — hamma joyga ruxsat (ochiq API, kod orqali himoyalangan)
CORS_ALLOW_ALL_ORIGINS = not _extra_origins

# ---------------------------------------------------------------------------
# DRF — anonymous rate limiting helps protect invitation codes from
# brute-force guessing (privacy requirement).
# ---------------------------------------------------------------------------
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.UserRateThrottle",
        "rest_framework.throttling.ScopedRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "120/min",
        "user": "600/min",
        "login": "10/min",
        "register": "5/min",
        "create": "30/min",
        "upload": "60/min",
        "claim": "20/min",
        "verify": "10/min",
        "resend": "5/min",
    },
}

# ---------------------------------------------------------------------------
# Rasm yuklash
# ---------------------------------------------------------------------------
# Taklifnomadagi rasm 5 MB gacha bo'lishi mumkin; JSON ichida data URL
# (base64) ko'rinishida keladi — ~6.7 MB matn. Django'ning standart 2.5 MB
# chegarasi buni rad etardi, shuning uchun oshiramiz.
DATA_UPLOAD_MAX_MEMORY_SIZE = 12 * 1024 * 1024

# ---------------------------------------------------------------------------
# Xavfsizlik sarlavhalari (SecurityMiddleware orqali)
# ---------------------------------------------------------------------------
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = "DENY"
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
# SSL redirect faqat prod'da (env orqali yoqiladi) — lokal testlar HTTP'da ishlaydi.
SECURE_SSL_REDIRECT = os.environ.get("DJANGO_SECURE_SSL_REDIRECT", "0") == "1"
SECURE_HSTS_SECONDS = int(os.environ.get("DJANGO_HSTS_SECONDS", "0") or 0)
SECURE_HSTS_INCLUDE_SUBDOMAINS = SECURE_HSTS_SECONDS > 0
SECURE_HSTS_PRELOAD = SECURE_HSTS_SECONDS > 0
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"
# Cookie'lar (agar sessiya ishlatilsa) faqat HTTPS'da.
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = False
