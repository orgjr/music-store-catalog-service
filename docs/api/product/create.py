from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response
from product.serializers import ProductSerializer


create_schema = extend_schema(
    summary="Create a product",
    description="Add a new product to the catalog. The category is optional, since it is decoupled from the product.",
    tags=["Products"],
    request=ProductSerializer,
    responses={
        201: OpenApiResponse(
            response=ProductSerializer,
            description="Product created successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid or missing fields",
        ),
        404: OpenApiResponse(description="Related resource not found"),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Create Product Request",
            summary="Example request body for creating a product",
            value={
                "category": 1,
                "name": "Fender Stratocaster",
                "slug": "fender-stratocaster",
                "description": "Classic electric guitar with versatile tone.",
                "price": "1499.99",
                "stock": 10,
                "is_active": True,
                "image_url": "https://cdn.example.com/products/fender-stratocaster.jpg",
            },
            request_only=True,
        ),
        OpenApiExample(
            "Create Product Response",
            summary="Example response after successful creation",
            value={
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
            response_only=True,
        ),
        OpenApiExample(
            "Create Product Validation Error",
            summary="Example of a validation error response",
            value={
                "name": ["This field is required."],
                "price": ["A valid number is required."],
                "category": ['Invalid pk "abc" - object does not exist.'],
            },
            response_only=True,
        ),
    ],
)
