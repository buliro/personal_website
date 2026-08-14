import os
from dotenv import load_dotenv
load_dotenv()

DEBUG = False

DOMAIN = os.getenv('DOMAIN')

if not DOMAIN:
    raise RuntimeError("DOMAIN environment variable is not configured")

ALLOWED_HOSTS = [DOMAIN] # Which HTTP Host headers Django accepts

SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# HTTP Strict Transport Security: pin HTTPS for one year, cover subdomains, and request preload.
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# CSP Configuration
# What resources can the browser load? │ What connections can the browser make?
CONTENT_SECURITY_POLICY = {
    'REPORT_ONLY': False,
    'DIRECTIVES': {
        'default-src': ("'self'",),
        'object-src': ("'none'",),
        'base-uri': ("'self'",),
        'form-action': ("'self'",),
        'frame-ancestors': ("'self'",),
        'connect-src': (
            "'self'",
            'https://lbapi.pythonanywhere.com',
            'https://leroybuliro.vercel.app',
            'https://www.google-analytics.com',
            'https://pagead2.googlesyndication.com',
            'https://*.google-analytics.com',
            'https://*.googlesyndication.com',
            'https://*.doubleclick.net',
        ),
        'script-src': (
            "'self'",
            "'unsafe-hashes'",
            # "'sha256-ZswfTY7H35rbv8WC7NXBoiC7WNu86vSzCDChNWwZZDM='",
            # "'sha256-MhtPZXr7+LpJUY5qtMutB+qWfQtMaPccfe7QXtCcEYc='",
            'https://www.googletagmanager.com',
            # 'https://pagead2.googlesyndication.com',
            'https://*.googlesyndication.com',
        ),
        'frame-src': (
            "'self'",
            'https://*.doubleclick.net',
            'https://*.googlesyndication.com',
        ),
        'style-src': (
            "'self'",
            'https://fonts.googleapis.com',
            # "'sha256-CyVh6myvuL7/hlDb1SHRcUVBYzvAneZ8Obc5B6/TppU='",
            # "'sha256-KMw8TxIWWqMCv4/kaGcCdtkmRx1SObCCZ7cZ4XzPrZk='",
            # "'sha256-Pe04B9I1t1EW8fOep19Xz8lwHAkvS4ueUssBtZNtAbA='",
            # "'sha256-+OsIn6RhyCZCUkkvtHxFtP0kU3CGdGeLjDd9Fzqdl3o='",
            # "'sha256-XhGGJD0oC39oLnCpPOhxDxadl9PIruOXTYb7daMvBlE='",
            # "'sha256-dhah5fRpAJbIgG8O86TFMB4vOZj3UuwEJqN/uqG+DqU='",
            # "'sha256-/us1lfvX6mL7tT369a/1DPVIRwEEzgmua4e449OEBH8='",
            # "'sha256-aSusyKKaDbGFR35hhl2EZo2UPAHbuK3l+L/hDk9R2fo='",
            # "'sha256-YS3Z0TQ/Fgxb+c1MkW93gFbYa1eu+Ot8PiKv+F22IXU='",
            # "'sha256-awFpFGEBZ7DrSaIzJ3G6EX/NVhZgoNmS34y1V23wh0k='",
            # "'sha256-qUJOdYyotQHv19EsmEToS8aerq1Mp7YSLI+26X9Jt/w='",
            # "'sha256-Ot5ViFC2DtNROJ08KxzIKNHooVIXlhtfLhG+avSrFGk='",
            # "'sha256-9LzCfPqPfUMtAKHfwvWm2N3YPajFw82mrBu7FB9MIQA='",
        ),
        'style-src-elem': (
            "'self'",
            'https://fonts.googleapis.com',
            # "'sha256-CyVh6myvuL7/hlDb1SHRcUVBYzvAneZ8Obc5B6/TppU='",
            # "'sha256-KMw8TxIWWqMCv4/kaGcCdtkmRx1SObCCZ7cZ4XzPrZk='",
            # "'sha256-Pe04B9I1t1EW8fOep19Xz8lwHAkvS4ueUssBtZNtAbA='",
            # "'sha256-+OsIn6RhyCZCUkkvtHxFtP0kU3CGdGeLjDd9Fzqdl3o='",
            # "'sha256-XhGGJD0oC39oLnCpPOhxDxadl9PIruOXTYb7daMvBlE='",
            # "'sha256-dhah5fRpAJbIgG8O86TFMB4vOZj3UuwEJqN/uqG+DqU='",
            # "'sha256-/us1lfvX6mL7tT369a/1DPVIRwEEzgmua4e449OEBH8='",
            # "'sha256-aSusyKKaDbGFR35hhl2EZo2UPAHbuK3l+L/hDk9R2fo='",
            # "'sha256-YS3Z0TQ/Fgxb+c1MkW93gFbYa1eu+Ot8PiKv+F22IXU='",
            # "'sha256-awFpFGEBZ7DrSaIzJ3G6EX/NVhZgoNmS34y1V23wh0k='",
            # "'sha256-qUJOdYyotQHv19EsmEToS8aerq1Mp7YSLI+26X9Jt/w='",
            # "'sha256-Ot5ViFC2DtNROJ08KxzIKNHooVIXlhtfLhG+avSrFGk='",
            # "'sha256-9LzCfPqPfUMtAKHfwvWm2N3YPajFw82mrBu7FB9MIQA='",
        ),
        'font-src': (
            "'self'",
            'https://fonts.gstatic.com',
        ),
        'img-src': (
            "'self'",
            'data:',
            'https://*.googleusercontent.com',
            'https://*.googlesyndication.com',
            'https://*.doubleclick.net',
        ),
        'manifest-src': ("'self'",),
    },
}

ADMIN_CSP_PATH_PREFIX = '/webmaster-palace/'

ADMIN_CONTENT_SECURITY_POLICY = {
    'REPORT_ONLY': False,
    'DIRECTIVES': {
        'default-src': ("'self'",),
        'script-src': (
            "'self'",
            # "'unsafe-inline'",
            # "'unsafe-eval'",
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
            'https://lbapi.pythonanywhere.com',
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

# CORS Configuration
# Which origins may make cross-origin requests? | What browser permissions are granted?
CORS_ALLOWED_ORIGINS = [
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

# CSRF ConfigurationC (TRUSTED_ORIGINS)
# Which origins Django trusts for unsafe requests? │ NOT a list of external services your site uses
CSRF_TRUSTED_ORIGINS = [
    'https://leroybuliro.vercel.app',
] # only add backend domain if the browser actually makes cross-origin unsafe requests to it:

CSRF_COOKIE_SAMESITE = 'None'
CSRF_COOKIE_SECURE = True

SESSION_COOKIE_SAMESITE = 'None'
SESSION_COOKIE_SECURE = True

CSRF_COOKIE_AGE = 6 * 30 * 24 * 60 * 60  # 6 months in seconds (approximation)
# CSRF_FAILURE_VIEW = 'core.errorviews.csrf_failure'

# Prevent MIME-type sniffing (adds X-Content-Type-Options: nosniff).
SECURE_CONTENT_TYPE_NOSNIFF = True

SESSION_COOKIE_AGE = 6 * 30 * 24 * 60 * 60
SESSION_EXPIRE_SECONDS = 6 * 30 * 24 * 60 * 60
# SESSION_EXPIRE_AFTER_LAST_ACTIVITY = True
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_TIMEOUT_REDIRECT = "/"

EMAIL_USE_TLS = True
