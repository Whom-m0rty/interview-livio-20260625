"""Minimal Django settings for the CRM collections API."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "interview-seed-not-a-real-secret"
DEBUG = True
ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "rest_framework",
    "crm",
]

MIDDLEWARE = []

ROOT_URLCONF = "interview.urls"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
    ],
}

# Enrichment service the summary endpoint pings. Placeholder for local/dev:
# 127.0.0.1:9 (discard port) refuses instantly so nothing hangs.
ENRICHMENT_URL = "http://127.0.0.1:9/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
USE_TZ = True
