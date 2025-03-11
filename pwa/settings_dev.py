import os
from dotenv import load_dotenv
load_dotenv(dotenv_path='.env.dev')

DEBUG = True

ALLOWED_HOSTS = [
    '127.0.0.1',
    "localhost",
    os.getenv('PUBLIC-IP'),
]

CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False
SECURE_SSL_REDIRECT = False