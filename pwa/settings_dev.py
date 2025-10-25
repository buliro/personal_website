import os
from dotenv import load_dotenv
load_dotenv(dotenv_path='.env.dev')

DEBUG = True

ALLOWED_HOSTS = [
    '127.0.0.1',
    "localhost",
    '192.168.88.21',
    os.getenv('PUBLIC-IP'),
]

CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False
SECURE_SSL_REDIRECT = False

# CORS Configuration for Development
CORS_ALLOW_ALL_ORIGINS = True  # Allow all origins in development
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