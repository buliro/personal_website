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
            "'unsafe-hashes'",
            "'sha256-ZswfTY7H35rbv8WC7NXBoiC7WNu86vSzCDChNWwZZDM='",
            "'sha256-MhtPZXr7+LpJUY5qtMutB+qWfQtMaPccfe7QXtCcEYc='",
            'https://www.googletagmanager.com',
        ),
        'style-src': (
            "'self'",
            'https://fonts.googleapis.com',
            "'sha256-CyVh6myvuL7/hlDb1SHRcUVBYzvAneZ8Obc5B6/TppU='",
            "'sha256-KMw8TxIWWqMCv4/kaGcCdtkmRx1SObCCZ7cZ4XzPrZk='",
            "'sha256-Pe04B9I1t1EW8fOep19Xz8lwHAkvS4ueUssBtZNtAbA='",
            "'sha256-+OsIn6RhyCZCUkkvtHxFtP0kU3CGdGeLjDd9Fzqdl3o='",
            "'sha256-XhGGJD0oC39oLnCpPOhxDxadl9PIruOXTYb7daMvBlE='",
            "'sha256-dhah5fRpAJbIgG8O86TFMB4vOZj3UuwEJqN/uqG+DqU='",
            "'sha256-/us1lfvX6mL7tT369a/1DPVIRwEEzgmua4e449OEBH8='",
            "'sha256-aSusyKKaDbGFR35hhl2EZo2UPAHbuK3l+L/hDk9R2fo='",
            "'sha256-YS3Z0TQ/Fgxb+c1MkW93gFbYa1eu+Ot8PiKv+F22IXU='",
            "'sha256-awFpFGEBZ7DrSaIzJ3G6EX/NVhZgoNmS34y1V23wh0k='",
            "'sha256-qUJOdYyotQHv19EsmEToS8aerq1Mp7YSLI+26X9Jt/w='",
            "'sha256-Ot5ViFC2DtNROJ08KxzIKNHooVIXlhtfLhG+avSrFGk='",
            "'sha256-9LzCfPqPfUMtAKHfwvWm2N3YPajFw82mrBu7FB9MIQA='",
        ),
        'style-src-elem': (
            "'self'",
            'https://fonts.googleapis.com',
            "'sha256-CyVh6myvuL7/hlDb1SHRcUVBYzvAneZ8Obc5B6/TppU='",
            "'sha256-KMw8TxIWWqMCv4/kaGcCdtkmRx1SObCCZ7cZ4XzPrZk='",
            "'sha256-Pe04B9I1t1EW8fOep19Xz8lwHAkvS4ueUssBtZNtAbA='",
            "'sha256-+OsIn6RhyCZCUkkvtHxFtP0kU3CGdGeLjDd9Fzqdl3o='",
            "'sha256-XhGGJD0oC39oLnCpPOhxDxadl9PIruOXTYb7daMvBlE='",
            "'sha256-dhah5fRpAJbIgG8O86TFMB4vOZj3UuwEJqN/uqG+DqU='",
            "'sha256-/us1lfvX6mL7tT369a/1DPVIRwEEzgmua4e449OEBH8='",
            "'sha256-aSusyKKaDbGFR35hhl2EZo2UPAHbuK3l+L/hDk9R2fo='",
            "'sha256-YS3Z0TQ/Fgxb+c1MkW93gFbYa1eu+Ot8PiKv+F22IXU='",
            "'sha256-awFpFGEBZ7DrSaIzJ3G6EX/NVhZgoNmS34y1V23wh0k='",
            "'sha256-qUJOdYyotQHv19EsmEToS8aerq1Mp7YSLI+26X9Jt/w='",
            "'sha256-Ot5ViFC2DtNROJ08KxzIKNHooVIXlhtfLhG+avSrFGk='",
            "'sha256-9LzCfPqPfUMtAKHfwvWm2N3YPajFw82mrBu7FB9MIQA='",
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
            os.getenv('DOMAIN'),
            'https://leroybuliro.vercel.app/',
            'https://www.google-analytics.com',
        ),
        'manifest-src': ("'self'",),
        'object-src': ("'none'",),
        'frame-ancestors': ("'self'",),
        'base-uri': ("'self'",),
        'form-action': ("'self'",),
    },
}

ADMIN_CSP_PATH_PREFIX = '/webmaster-palace/'

ADMIN_CONTENT_SECURITY_POLICY = {
    'REPORT_ONLY': False,
    'DIRECTIVES': {
        'default-src': ("'self'",),
        'script-src': (
            "'self'",
            "'unsafe-inline'",
            "'unsafe-eval'",
            "'unsafe-hashes'",
            'https://www.googletagmanager.com',
        ),
        'style-src': (
            "'self'",
            "'unsafe-inline'",
            'https://fonts.googleapis.com',
        ),
        'style-src-elem': (
            "'self'",
            "'unsafe-inline'",
            'https://fonts.googleapis.com',
        ),
        'font-src': (
            "'self'",
            'https://fonts.gstatic.com',
        ),
        'img-src': (
            "'self'",
            'data:',
            'blob:',
        ),
        'connect-src': (
            "'self'",
            os.getenv('DOMAIN'),
            'https://leroybuliro.vercel.app/',
            'https://www.google-analytics.com',
        ),
        'manifest-src': ("'self'",),
        'object-src': ("'none'",),
        'frame-ancestors': ("'self'",),
        'base-uri': ("'self'",),
        'form-action': ("'self'",),
    },
}

SECURE_SSL_REDIRECT = True

CSRF_TRUSTED_ORIGINS = [
    'https://leroybuliro.vercel.app/*',
    'https://leroybuliro.vercel.app',
    'https://www.googletagmanager.com',
    'https://www.google-analytics.com',
]

CSRF_COOKIE_SAMESITE = 'None'
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SAMESITE = 'None'
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_AGE = 4 * 30 * 24 * 60 * 60  # 4 months in seconds (approximation)
# CSRF_FAILURE_VIEW = 'core.errorviews.csrf_failure'

# Prevent MIME-type sniffing (adds X-Content-Type-Options: nosniff).
SECURE_CONTENT_TYPE_NOSNIFF = True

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
    os.getenv('DOMAIN'),
    'https://leroybuliro.vercel.app',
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
