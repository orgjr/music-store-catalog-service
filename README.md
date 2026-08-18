# Music Store Catalog API

RESTful API for managing a music store catalog with products, categories, and customer comments.

## Stack

| Layer     | Technology                            |
| --------- | ------------------------------------- |
| Framework | Python 3.13 + Django 6.0              |
| API       | Django REST Framework 3.17            |
| Schema    | drf-spectacular 0.30 (OpenAPI 3.0)    |
| Docs UI   | Swagger UI + Redoc (sidecar)          |
| Database  | SQLite (dev) / in-memory (tests)      |
| Tests     | pytest 9 + pytest-django, factory_boy |
| Server    | Gunicorn / runserver                  |
| Container | Docker + docker-compose               |

## Quick start

```bash
cp .env.example .env
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Or with Docker:

```bash
docker compose up
```

## Available endpoints

| Method                     | Endpoint                 | Description                                          |
| -------------------------- | ------------------------ | ---------------------------------------------------- |
| GET                        | `/api/v1/`               | API index / service metadata                         |
| GET                        | `/api/v1/health/`        | Health check                                         |
| GET                        | `/api/v1/schema/`        | OpenAPI 3.0 schema (JSON)                            |
| GET                        | `/api/v1/docs/`          | Swagger UI                                           |
| GET                        | `/api/v1/redoc/`         | Redoc                                                |
| GET / POST                 | `/api/v1/product/`       | List / Create products                               |
| GET / PUT / PATCH / DELETE | `/api/v1/product/{slug}/` | Retrieve / Update / Partial update / Delete product  |
| GET / POST                 | `/api/v1/category/`      | List / Create categories                             |
| GET / PUT / PATCH / DELETE | `/api/v1/category/{id}/` | Retrieve / Update / Partial update / Delete category |
| GET / POST                 | `/api/v1/comment/`       | List / Create comments                               |
| GET / PUT / PATCH / DELETE | `/api/v1/comment/{id}/`  | Retrieve / Update / Partial update / Delete comment  |

## Models

### Category

| Field         | Type           | Constraints      |
| ------------- | -------------- | ---------------- |
| `id`          | BigInteger     | PK, auto         |
| `name`        | Char(100)      | unique, required |
| `slug`        | SlugField(100) | unique, required |
| `description` | Text           | optional         |
| `created_at`  | DateTime       | auto             |
| `updated_at`  | DateTime       | auto             |

Ordered by `name`.

### Product

| Field         | Type            | Constraints       |
| ------------- | --------------- | ----------------- |
| `uuid`        | UUID            | PK, auto          |
| `category`    | FK → Category   | SET_NULL, optional |
| `name`        | Char(200)       | required          |
| `slug`        | SlugField(200)  | unique, required  |
| `description` | Text            | optional          |
| `price`       | Decimal(10,2)   | required          |
| `stock`       | PositiveInteger | default `0`       |
| `is_active`   | Boolean         | default `True`    |
| `image_url`   | URLField(250)   | optional          |
| `created_at`  | DateTime        | auto              |
| `updated_at`  | DateTime        | auto              |

Ordered by `name`. Products are addressed by `slug` in detail endpoints.

### Comment

| Field         | Type         | Constraints       |
| ------------- | ------------ | ----------------- |
| `id`          | BigInteger   | PK, auto          |
| `product`     | FK → Product | CASCADE, required |
| `author_name` | Char(100)    | required          |
| `email`       | EmailField   | required          |
| `body`        | Text         | required          |
| `rating`      | SmallInteger | 1–5, required     |
| `is_approved` | Boolean      | default `False`   |
| `created_at`  | DateTime     | auto              |
| `updated_at`  | DateTime     | auto              |

Ordered by `-created_at` (newest first).

## OpenAPI documentation

The API is fully documented with **drf-spectacular**. All endpoints include:

- `summary` and `description`
- Tags (`App`, `Products`, `Categories`, `Comments`)
- Request and response serializers
- Response descriptions for every status code
- `OpenApiExample` for success and error payloads
- Error status codes: `400` (validation), `404` (not found), `500` (internal error)

### Generating the schema

```bash
python manage.py spectacular --file schema.yaml
python manage.py spectacular --format openapi-json --file schema.json
```

### Validating the schema

```bash
python manage.py spectacular --validate
```

## Settings environments

| File                              | Usage                             |
| --------------------------------- | --------------------------------- |
| `catalog/settings/base.py`        | Shared configuration              |
| `catalog/settings/development.py` | Local dev (`DEBUG=True`)          |
| `catalog/settings/testing.py`     | pytest and `manage.py test` (in-memory DB, MD5 hasher) |
| `catalog/settings/production.py`  | Production (`DEBUG=False`)        |

Set via `DJANGO_SETTINGS_MODULE` env var or `--settings` flag.

## Tests

### Stack

- **pytest 9** + **pytest-django** for test discovery and runner
- **factory_boy 3.3** with **Faker** for test data generation
- **django.test.TestCase** for model and serializer tests
- **rest_framework.test.APITestCase** for endpoint tests (`self.client`)

### Running

```bash
# All tests (pytest)
pytest

# All tests (Django test runner, uses catalog.settings.testing automatically)
python manage.py test

# Per app
pytest product/
pytest category/
pytest comment/
pytest catalog/

# With verbose output
pytest -v

# With coverage (if pytest-cov installed)
pytest --cov
```

### Test structure

| Test class        | Inherits                          | Scope                                                                                               |
| ----------------- | --------------------------------- | --------------------------------------------------------------------------------------------------- |
| `*ModelTest`      | `django.test.TestCase`            | Model creation, `__str__`, constraints, ordering, cascades                                          |
| `*SerializerTest` | `django.test.TestCase`            | Validation, deserialization, read-only fields, edge values                                          |
| `*EndpointTest`   | `rest_framework.test.APITestCase` | CRUD operations, pagination                                                                         |
| `*NegativeTest`   | `rest_framework.test.APITestCase` | 404 (not found), 400 (validation: missing fields, duplicates, invalid formats, out-of-range values) |
| `SmokeTest`       | `rest_framework.test.APITestCase` | Index, health, schema, Swagger UI, Redoc                                                            |
| `FullFlowTest`    | `rest_framework.test.APITestCase` | Chained creation (category → product → comment) and listing                                         |
| `FactoryTest`     | `django.test.TestCase`            | Verify all three factories produce valid instances                                                  |

**Current test count: 91 tests, all passing.**

### Factories

```python
CategoryFactory()
ProductFactory()      # auto-creates related Category via SubFactory
CommentFactory()      # auto-creates related Product via SubFactory
```

Override any field when needed:

```python
CategoryFactory(name="Drums", slug="drums")
ProductFactory(category=my_category, price="2499.99")
CommentFactory(product=my_product, rating=5, is_approved=True)
```
