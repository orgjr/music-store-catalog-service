from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import (
    bad_request_invalid_query_response,
    internal_server_error_response,
)
from product.serializers import ProductSerializer


list_schema = extend_schema(
    summary="List products",
    description="Retrieve a paginated list of all products, including inactive ones.",
    tags=["Products"],
    responses={
        200: OpenApiResponse(
            response=ProductSerializer(many=True),
            description="A paginated list of products",
        ),
        400: bad_request_invalid_query_response,
        404: OpenApiResponse(description="No products found for the given criteria"),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Product List Response",
            summary="Example of a paginated product list",
            value=[
                {
                    "uuid": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                    "category": 1,
                    "name": "Fender Stratocaster",
                    "slug": "fender-stratocaster",
                    "description": "Classic electric guitar with versatile tone.",
                    "price": "1499.99",
                    "stock": 10,
                    "is_active": True,
                    "image_url": "https://cdn.example.com/products/fender-stratocaster.jpg",
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:00:00Z",
                },
                {
                    "uuid": "b2c3d4e5-6f7a-8b9c-0d1e-2f3a4b5c6d7e",
                    "category": 1,
                    "name": "Gibson Les Paul",
                    "slug": "gibson-les-paul",
                    "description": "Iconic electric guitar with rich sound.",
                    "price": "2499.99",
                    "stock": 5,
                    "is_active": True,
                    "image_url": None,
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:00:00Z",
                },
            ],
            response_only=True,
        ),
    ],
)
