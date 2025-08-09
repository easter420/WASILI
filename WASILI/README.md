
# WASILI - Django REST Framework Stub

This repository contains a minimal Django + Django REST Framework project skeleton
for the WASILI taxi booking platform.

It includes:
- JWT authentication (djangorestframework-simplejwt) configured in settings.
- Apps: users, rides, payments
- Swagger UI integration (drf-yasg)
- Dockerfile + docker-compose.yml (Postgres + web service)
- OpenAPI spec and Postman collection placeholders

## Quick start (local, SQLite fallback)

1. Create a virtualenv and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. Apply migrations and create superuser:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

3. Run development server:
   ```bash
   python manage.py runserver
   ```

## Docker (recommended)

An example `docker-compose.yml` is provided. To run with Docker:
```bash
docker-compose up --build
```

## Notes

This is a starter skeleton. You will likely want to:
- Flesh out serializers, business logic, and tests.
- Add production-ready settings (SECRET_KEY, DEBUG toggle).
- Configure M-Pesa or payment provider integrations.


## OTP Demo

Use the Postman collection to request an OTP:
1. POST to `/api/v1/users/otp/request/` with `{"phone":"+254700000001"}`
2. Check server logs / console to see the printed OTP code (development-only)
3. POST to `/api/v1/users/otp/verify/` with `{"phone":"+254700000001","code":"<CODE>"}` to receive JWT tokens.

## M-Pesa (Daraja) Demo

A template `payments/daraja.py` is included showing how to form an STK Push payload.
This is a template — replace sandbox URLs, consumer key, and secret with real credentials.
A callback endpoint `/api/v1/payments/daraja/callback/` is provided to accept provider webhooks.
