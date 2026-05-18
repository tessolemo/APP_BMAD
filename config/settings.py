"""Configuration Django — secrets et MySQL via variables d'environnement (.env)."""

from __future__ import annotations

import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent

try:
    from dotenv import load_dotenv

    load_dotenv(BASE_DIR / ".env")
except ImportError:
    pass


def _env_required(key: str, default: str | None = None) -> str:
    value = os.environ.get(key)
    if value is None or str(value).strip() == "":
        if default is not None:
            return default
        raise ImproperlyConfigured(
            f"Variable d'environnement obligatoire absente ou vide : {key}. "
            "Copiez `.env.example` vers `.env` et renseignez les valeurs."
        )
    return value


DEBUG = os.environ.get("DEBUG", "True").lower() in ("true", "1", "yes")

SECRET_KEY = _env_required("SECRET_KEY", default="rA5txeYimZU9n3iyUU864k62ZSnGFtr35MGc0LP8jzPZIqJc2w" if DEBUG else None)

ALLOWED_HOSTS = [
    h.strip()
    for h in os.environ.get("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
    if h.strip()
]

# Valeurs par défaut pour le développement local (DEBUG=True)
if DEBUG:
    DB_NAME_DEFAULT = "app_bmad"
    DB_USER_DEFAULT = "root"
    DB_PASSWORD_DEFAULT = "root"
    DB_HOST_DEFAULT = "127.0.0.1"
    DB_PORT_DEFAULT = "3306"
else:
    DB_NAME_DEFAULT = None
    DB_USER_DEFAULT = None
    DB_PASSWORD_DEFAULT = None
    DB_HOST_DEFAULT = None
    DB_PORT_DEFAULT = None

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "library.apps.LibraryConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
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
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": _env_required("DB_NAME", default=DB_NAME_DEFAULT),
        "USER": _env_required("DB_USER", default=DB_USER_DEFAULT),
        "PASSWORD": os.environ.get("DB_PASSWORD", DB_PASSWORD_DEFAULT if DEBUG else ""),
        "HOST": os.environ.get("DB_HOST", DB_HOST_DEFAULT if DEBUG else "127.0.0.1"),
        "PORT": os.environ.get("DB_PORT", DB_PORT_DEFAULT if DEBUG else "3306"),
        "OPTIONS": {
            "charset": "utf8mb4",
            "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Configuration authentification Django
LOGIN_URL = "library:login"
LOGIN_REDIRECT_URL = "library:home"
SESSION_COOKIE_SECURE = False  # False en local (pas HTTPS imposée au MVP)

LANGUAGE_CODE = "fr-fr"
TIME_ZONE = "Europe/Paris"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
