from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response, not_found_example
from product.serializers import ProductSerializer


update_schema = extend_schema(
    summary="Update a product",
    description="Fully update an existing product. All required fields must be provided. The category is optional, since it is decoupled from the product.",
    tags=["Products"],
    request=ProductSerializer,
    responses={
        200: OpenApiResponse(
            response=ProductSerializer,
            description="Product updated successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid or missing fields",
        ),
        404: OpenApiResponse(
            description="Product not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Update Product Request",
            summary="Example request body for updating a product",
            value={
                "category": 2,
                "name": "Fender Stratocaster (Updated)",
                "slug": "fender-stratocaster-updated",
                "description": "Updated description for this classic guitar.",
                "price": "1599.99",
                "stock": 8,
                "is_active": True,
                "image_url": "https://cdn.example.com/products/fender-stratocaster-updated.jpg",
            },
            request_only=True,
        ),
        OpenApiExample(
            "Update Product Response",
            summary="Example response after successful update",
            value={
                "uuid": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                "category": 2,
                "name": "Fender Stratocaster (Updated)",
                "slug": "fender-stratocaster-updated",
                "description": "Updated description for this classic guitar.",
                "price": "1599.99",
                "stock": 8,
                "is_active": True,
                "image_url": "https://cdn.example.com/products/fender-stratocaster-updated.jpg",
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T12:30:00Z",
            },
            response_only=True,
        ),
        not_found_example,
    ],
)
