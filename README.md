# Single-Vendor E-Commerce REST API

A backend REST API for a single-vendor e-commerce platform built with Django and Django REST Framework, featuring JWT authentication, product filtering/search, cart and order management, SSLCommerz payment integration, and interactive Swagger API documentation.

## Key Features
- **JWT Authentication:** User registration and login endpoints (`/api/v1/auth/registration/`, `/api/v1/auth/`) using `dj-rest-auth` and Simple JWT (`Bearer` token with refresh token rotation).
- **Catalog, Cart & Orders:** Full CRUD endpoints (`/api/v1/`) for `categories`, `products`, `cart-items`, and `orders`, with category filtering, search (`name`, `description`), and ordering (`price`, `created_at`).
- **SSLCommerz Payment Integration:** Payment initiation (`POST /api/v1/payments/initiate/<order_id>/`) and success callback handling (`POST /api/v1/payments/success/`) updating order payment status, order status, and transaction ID.
- **Interactive API Docs:** OpenAPI schema (`/api/schema/`) and Swagger UI (`/api/docs/`) powered by `drf-spectacular`.

## Tech Stack
- **Framework:** Django, Django REST Framework
- **Authentication:** `dj-rest-auth`, `django-allauth`, `djangorestframework-simplejwt`
- **Database:** PostgreSQL (`postgres:16-alpine` via Docker on host port `5433`)
- **Payment Gateway:** SSLCommerz
- **API Documentation:** `drf-spectacular` (Swagger UI)

## Run PostgreSQL with Docker

Start a PostgreSQL container mapped to host port `5433`:

```bash
docker run --name ecommerce-pg \
  -e POSTGRES_DB=ecommerce_db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres123 \
  -p 5433:5432 \
  -d postgres:16-alpine
