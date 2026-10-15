"""
Django settings of the dummy django-cms project, to be extended by the settings of the tested plugin
(eg. "from test_app.settings import *" then "INSTALLED_APPS += ['my_plugin']").

Supports django 4.2+ and django-cms 3.11+. Unsuitable for production (DEBUG, hardcoded secret key...).
"""

import importlib.util
import os
import tempfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SECRET_KEY = "django-cms-plugin-tester-insecure-secret-key"

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]

SITE_ID = 1

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sites",
    "cms",
    "menus",
    "treebeard",
    "sekizai",
    "test_app",
]

# Optional apps, enabled when installed
for _app in ["djangocms_admin_style", "djangocms_versioning"]:
    if importlib.util.find_spec(_app) is not None:
        if _app == "djangocms_admin_style":
            INSTALLED_APPS.insert(0, _app)  # must be before django.contrib.admin
        else:
            INSTALLED_APPS.append(_app)

MIDDLEWARE = [
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "cms.middleware.user.CurrentUserMiddleware",
    "cms.middleware.page.CurrentPageMiddleware",
    "cms.middleware.toolbar.ToolbarMiddleware",
    "cms.middleware.language.LanguageCookieMiddleware",
]

X_FRAME_OPTIONS = "SAMEORIGIN"  # django-cms edits pages in iframes

ROOT_URLCONF = "test_app.urls"

WSGI_APPLICATION = "test_app.wsgi.application"

# A temporary sqlite database by default, delete the file to start from scratch
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.environ.get("DJANGO_TEST_DB_PATH",
                               os.path.join(tempfile.gettempdir(), "django_cms_plugin_tester.sqlite3")),
    }
}

DEFAULT_AUTO_FIELD = "django.db.models.AutoField"

LANGUAGE_CODE = "en"

LANGUAGES = [
    ("en", "EN"),
    ("fr", "FR"),
]

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True

STATIC_URL = "/static/"
MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(tempfile.gettempdir(), "django_cms_plugin_tester_media")

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.template.context_processors.i18n",
                "django.template.context_processors.media",
                "django.template.context_processors.static",
                "django.template.context_processors.tz",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "sekizai.context_processors.sekizai",
                "cms.context_processors.cms_settings",
            ],
        },
    },
]

CMS_TEMPLATES = [
    ("page.html", "Page"),
]

CMS_CONFIRM_VERSION4 = True  # needed by django-cms>=4, ignored by older versions

CMS_LANGUAGES = {
    1: [
        {
            "code": "en",
            "name": "EN",
            "public": True,
            "redirect_on_fallback": True,
            "hide_untranslated": False,
        },
        {
            "code": "fr",
            "name": "FR",
            "public": True,
            "redirect_on_fallback": True,
            "hide_untranslated": False,
        },
    ],
    "default": {
        "public": True,
        "redirect_on_fallback": True,
        "hide_untranslated": False,
    },
}
