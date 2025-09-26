from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Dev secret key (ok for local/testing, not for production)
SECRET_KEY = "dev-not-for-production"

# Debug mode on for development, should be False in production
DEBUG = True

# Allowed hosts in dev (DEBUG = True makes this less strict anyway)
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

# Minimal apps only:
# - sessions: we need it to keep processed text between views
# - staticfiles: useful if we add CSS/JS, for now no styling was added according to minimal approach
# Removed: admin, auth, contenttypes, messages (not needed here)
INSTALLED_APPS = [
    "django.contrib.sessions",
    "django.contrib.staticfiles",
]

# Only the middleware we really need here:
# - security: basic safety features
# - sessions: keeps processed text in the session between pages
# - common: handles minor stuff like adding a slash at the end of URLs
# - csrf: protects our upload form on POST

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]

# Our project URL configuration (urls.py)
ROOT_URLCONF = "textshuffle.urls"

# Templates config: uses templates folder at project root directory
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],
    "APP_DIRS": True,
    "OPTIONS": {
        "context_processors": [
            # gives access to request in templates (needed for csrf_token)
            "django.template.context_processors.request",
        ],
    },
}]

# WSGI entry point for project is set in wsgi.py application function
WSGI_APPLICATION = "textshuffle.wsgi.application"

# SQLite is enough here (used mainly for sessions)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Localization
LANGUAGE_CODE = "pl"
TIME_ZONE = "Europe/Warsaw"
USE_I18N = True
USE_TZ = True

# Static files served at /static/
STATIC_URL = "/static/"