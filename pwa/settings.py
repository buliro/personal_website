import os
from dotenv import load_dotenv
load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# BASE_DIR = Path(__file__).resolve().parent.parent
# BASE_DIR = "leroybuliro.com"
SECRET_KEY = os.getenv('PRIVATE-KEY')

# React build configuration
REACT_BUILD_DIR = os.path.join(BASE_DIR, 'react_build')

# Angular build configuration
ANGULAR_BUILD_DIR = os.path.join(BASE_DIR, 'angular_build/browser')

if os.getenv('ENVIRONMENT') == "development":
    from pwa.settings_dev import *
else:
    from pwa.settings_prod import *

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sitemaps',
    'csp',
    'account',
    'core',
    'api',
    'shop',
    # 'store',
    
    # Addons
    'ckeditor',
    # 'django_ckeditor_5',
    'rest_framework',
    'corsheaders',
    'graphene_django',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'csp.middleware.CSPMiddleware',
    'pwa.middleware.AdminCSPMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django_session_timeout.middleware.SessionTimeoutMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'pwa.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            REACT_BUILD_DIR, # Home
            ANGULAR_BUILD_DIR, # IT Consultation
            os.path.join(BASE_DIR, 'templates'), # Admin panel
            ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'pwa.wsgi.application'

USE_SQLITE_AS_DEFAULT = os.getenv('USE_SQLITE_AS_DEFAULT', 'False').lower() in ('1', 'true', 'yes')
SQLITE_DB_NAME = os.getenv('SQLITE_DB_NAME', 'db.sqlite3')
SQLITE_DB_PATH = os.getenv('SQLITE_DB_PATH', os.path.join(BASE_DIR, SQLITE_DB_NAME))

MYSQL_DATABASE_CONFIG = {
    # 'ENGINE': 'django.db.backends.mysql',
    'ENGINE': 'mysql.connector.django',
    'NAME': os.getenv('DBname'),
    'USER': os.getenv('DBuser'),
    'PASSWORD': os.getenv('DBpwd'),
    'HOST': os.getenv('DBhost'),
    'PORT': os.getenv('DBport'),
    'OPTIONS': {
        'sql_mode': "STRICT_TRANS_TABLES",
        "init_command": "SET default_storage_engine=INNODB",
        'charset': 'utf8mb4',
    }
}

SQLITE_DATABASE_CONFIG = {
    'ENGINE': 'django.db.backends.sqlite3',
    'NAME': SQLITE_DB_PATH,
}

DATABASES = {
    'default': SQLITE_DATABASE_CONFIG if USE_SQLITE_AS_DEFAULT else MYSQL_DATABASE_CONFIG,
    'mysql': MYSQL_DATABASE_CONFIG,
    'sqlite': SQLITE_DATABASE_CONFIG,
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {
            'min_length': 8,
        }
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.BCryptSHA256PasswordHasher',
    'django.contrib.auth.hashers.PBKDF2PasswordHasher',
    'django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher',
    'django.contrib.auth.hashers.Argon2PasswordHasher',
    'django.contrib.auth.hashers.ScryptPasswordHasher',
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_L10N = True
USE_TZ = True

AUTH_USER_MODEL = 'account.User'
LOGIN_URL = '/account/auth/'
LOGOUT_URL = 'logout'
# LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/"

MESSAGE_STORAGE = 'django.contrib.messages.storage.fallback.FallbackStorage'

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'static')

STATICFILES_DIRS = [
    # os.path.join(BASE_DIR, 'static_cdn'),
    os.path.join(REACT_BUILD_DIR, 'static'),
    os.path.join(ANGULAR_BUILD_DIR, 'assets'),
]

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_DIRS = [ 
    os.path.join("../", 'media'),
    ]

TEMP = os.path.join(BASE_DIR, 'media_cdn/temp')

# AmazonS3 configurations
# DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
# STATICFILES_STORAGE = 'storages.backends.s3boto3.S3StaticStorage'
# AWS_S3_SESSION_PROFILE = os.getenv('')
# AWS_ACCESS_KEY_ID = os.getenv('')
# AWS_SECRET_ACCESS_KEY = os.getenv('')
# AWS_STORAGE_BUCKET_NAME = os.getenv('')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

GRAPHENE = {
    'SCHEMA': 'shop.schema.schema',
}

GRAPHQL_MAX_DEPTH = 6
GRAPHQL_QUERY_MAX_LENGTH = 4000

CKEDITOR_CONFIGS = {
    'full_editor': {
        'toolbar': 'full',
    },
    'custom_editor': {
        'toolbar': 'Custom',
        'toolbar_Custom': [
            ['Bold', 'Italic', 'Underline'],
            ['NumberedList', 'BulletedList', '-', 'Outdent', 'Indent', '-', 'JustifyLeft', 'JustifyCenter', 'JustifyRight', 'JustifyBlock'],
            ['Link', 'Unlink'],
            ['RemoveFormat', 'Source']
        ]
    },
}

# SMPT Configuration
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = os.getenv('SMPT-HOST')
EMAIL_PORT = os.getenv('SMPT-PORT')
EMAIL_HOST_USER = os.getenv('SMPT-USER')
EMAIL_HOST_PASSWORD = os.getenv('SMPT-PWD')

# Django REST Framework Configuration
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.BasicAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '20/min',
        'user': '120/min',
    },
}
