import os

import dj_database_url
import django_heroku
from google.oauth2 import service_account

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DEBUG = os.environ.get("DEBUG", "false").lower() == "true"

CORS_ORIGIN_WHITELIST = [
    origin
    for origin in os.environ.get(
        "CORS_ORIGIN_WHITELIST",
        "http://localhost:3000,http://127.0.0.1:8080",
    ).split(",")
    if origin
]

WEBPUSH_SETTINGS = {
    "VAPID_PUBLIC_KEY": os.environ.get("VAPID_PUBLIC_KEY", ""),
    "VAPID_PRIVATE_KEY": os.environ.get("VAPID_PRIVATE_KEY", ""),
    "VAPID_ADMIN_EMAIL": os.environ.get("VAPID_ADMIN_EMAIL", "admin@example.com"),
}

# Optional Google Cloud Storage support when credentials are provided.
GS_CREDENTIALS_FILE = os.environ.get("GS_CREDENTIALS_FILE")
GS_BUCKET_NAME = os.environ.get("GS_BUCKET_NAME")
if GS_CREDENTIALS_FILE and GS_BUCKET_NAME:
    DEFAULT_FILE_STORAGE = "storages.backends.gcloud.GoogleCloudStorage"
    GS_FILE_OVERWRITE = False
    GS_DEFAULT_ACL = os.environ.get("GS_DEFAULT_ACL", "publicRead")
    GS_CREDENTIALS = service_account.Credentials.from_service_account_file(
        GS_CREDENTIALS_FILE
    )

# Note that this should be overriden by django_heroku, but this is here as a fallback.
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "change-me-in-prod")

DATABASES = {"default": dj_database_url.config(conn_max_age=600)}

STRIPE_SECRET_KEY = os.environ.get("STRIPE_SECRET_KEY", "")
STRIPE_WEBHOOK_SECRET = os.environ.get("STRIPE_WEBHOOK_SECRET", "")
STRIPE_SUBSCRIPTION_PAYMENT_PLAN = os.environ.get(
    "STRIPE_SUBSCRIPTION_PAYMENT_PLAN", ""
)

# Django heroku handles the following: Databases, secret key, static files, allowed hosts.
django_heroku.settings(locals())
