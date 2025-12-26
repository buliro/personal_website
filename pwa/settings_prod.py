import os
from dotenv import load_dotenv
load_dotenv()

DEBUG = False

ALLOWED_HOSTS = [
    os.getenv('DOMAIN'),
]

CONTENT_SECURITY_POLICY = {
    'REPORT_ONLY': False,
    'DIRECTIVES': {
        'default-src': ("'self'",),
        'script-src': (
            "'self'",
            'https://www.googletagmanager.com',
        ),
        'style-src': (
            "'self'",
            'https://fonts.googleapis.com',
        ),
        'font-src': (
            "'self'",
            'https://fonts.gstatic.com',
        ),
        'img-src': (
            "'self'",
            'data:',
        ),
        'connect-src': (
            "'self'",
            'https://leroybuliro.pythonanywhere.com',
            'https://www.google-analytics.com',
        ),
        'manifest-src': ("'self'",),
        'object-src': ("'none'",),
        'frame-ancestors': ("'self'",),
        'base-uri': ("'self'",),
        'form-action': ("'self'",),
    },
}

CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True

# Prevent MIME-type sniffing (adds X-Content-Type-Options: nosniff).
SECURE_CONTENT_TYPE_NOSNIFF = True

CSRF_COOKIE_AGE = 4 * 30 * 24 * 60 * 60  # 4 months in seconds (approximation)
# CSRF_FAILURE_VIEW = 'core.errorviews.csrf_failure'

SESSION_EXPIRE_SECONDS = 2 * 60 * 60 #2hrs
SESSION_EXPIRE_AFTER_LAST_ACTIVITY = True
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_TIMEOUT_REDIRECT = "/"

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# HTTP Strict Transport Security: pin HTTPS for one year, cover subdomains, and request preload.
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

EMAIL_USE_TLS = True

# CORS Configuration
CORS_ALLOWED_ORIGINS = [
    "https://leroybuliro.pythonanywhere.com",
]

CORS_ALLOW_CREDENTIALS = True

CORS_ALLOWED_HEADERS = [
    'accept',
    'accept-encoding',
    'authorization',
    'content-type',
    'dnt',
    'origin',
    'user-agent',
    'x-csrftoken',
    'x-requested-with',
]

CORS_ALLOWED_METHODS = [
    'DELETE',
    'GET',
    'OPTIONS',
    'PATCH',
    'POST',
    'PUT',
]