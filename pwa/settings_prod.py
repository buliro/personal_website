import os
from dotenv import load_dotenv
load_dotenv()

DEBUG = False

ALLOWED_HOSTS = [
    os.getenv('DOMAIN'),
]

# Content Security Policy (enforced)
# Enforce policy instead of report-only mode.
CSP_REPORT_ONLY = False

# Default fallback for resource types without an explicit directive.
CSP_DEFAULT_SRC = ("'self'",)

# Allow scripts from same origin and Google Tag Manager (gtag.js).
CSP_SCRIPT_SRC = (
    "'self'",
    'https://www.googletagmanager.com',
)

# Permit styles from same origin and Google Fonts.
CSP_STYLE_SRC = (
    "'self'",
    'https://fonts.googleapis.com',
)

# Permit font files from same origin and Google Fonts CDN.
CSP_FONT_SRC = (
    "'self'",
    'https://fonts.gstatic.com',
)

# Allow images served locally or inlined as data URIs.
CSP_IMG_SRC = (
    "'self'",
    'data:',
)

# Allow fetch/XHR connections to the API backend and Google Analytics endpoints.
CSP_CONNECT_SRC = (
    "'self'",
    'https://leroybuliro.pythonanywhere.com',
    'https://www.google-analytics.com',
)

# Restrict manifest loading to same origin (PWA manifest).
CSP_MANIFEST_SRC = ("'self'",)

# Disallow plugins such as Flash or Java.
CSP_OBJECT_SRC = ("'none'",)

# Ensure only same-origin pages can embed this site.
CSP_FRAME_ANCESTORS = ("'self'",)

# Restrict <base> tag to same origin to prevent URL rewriting attacks.
CSP_BASE_URI = ("'self'",)

# Only allow form submissions back to this origin.
CSP_FORM_ACTION = ("'self'",)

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