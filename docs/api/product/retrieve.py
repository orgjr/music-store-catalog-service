from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response, not_found_example
from product.serializers import ProductSerializer


retrieve_schema = extend_schema(
    summary="Retrieve a product",
    description="Get detailed information about a specific product by its slug.",
    tags=["Products"],
    responses={
        200: OpenApiResponse(
            response=ProductSerializer,
            description="Product details returned successfully",
        ),
        400: OpenApiResponse(
            description="Bad request - invalid ID format or query parameters"
        ),
        404: OpenApiResponse(
            description="Product not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Product Detail Response",
            summary="Example of a single product response",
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
        not_found_example,
    ],
)
