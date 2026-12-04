# E-Commerce REST API

A backend REST API for an e-commerce platform built with Django and Django REST Framework, featuring authentication, order/payment workflows, and interactive Swagger API documentation.

## Tech Stack
- **Backend:** Python, Django, Django REST Framework
- **Database:** PostgreSQL (running via Docker container)
- **API Documentation:** Swagger UI (`/api/docs/`)

## Run PostgreSQL with Docker

Start a PostgreSQL container:

```bash
docker run --name ecommerce-pg \
  -e POSTGRES_DB=ecommerce_db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres123 \
  -p 5433:5432 \
  -d postgres:16-alpine
