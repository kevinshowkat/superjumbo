# Jumbo Server

Django REST API that powers the Jumbo web client.

## Quickstart

```bash
cd apps/server
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

The server listens on `http://127.0.0.1:8000` and the API root is `/api`.

## Environment

Configuration is driven by environment variables (see `.env.example`). At minimum set:

- `DJANGO_SECRET_KEY` – any random string for local dev.
- `CORS_ORIGIN_WHITELIST` – comma separated list of allowed front-end origins (defaults include `http://localhost:8080`).
- `STRIPE_*` and `VAPID_*` – optional; set only if you need payments or push locally.
- `REDIS_URL` – only required if you want to run celery workers.

## Celery workers (optional)

If you need background jobs, start Redis (`brew install redis && redis-server`) then run:

```bash
heroku local
```
