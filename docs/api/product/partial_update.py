from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response
from product.serializers import ProductSerializer


partial_update_schema = extend_schema(
    summary="Partially update a product",
    description="Partially update an existing product. Only provided fields will be modified.",
    tags=["Products"],
    request=ProductSerializer,
    responses={
        200: OpenApiResponse(
            response=ProductSerializer,
            description="Product partially updated successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid data provided",
        ),
        404: OpenApiResponse(
            description="Product not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Partial Update Product Request",
            summary="Example request body for partially updating a product",
            value={
                "price": "1399.99",
                "stock": 15,
            },
            request_only=True,
        ),
        OpenApiExample(
            "Partial Update Product Response",
            summary="Example response after successful partial update",
            value={
                "uuid": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                "category": 2,
                "name": "Fender Stratocaster (Updated)",
                "slug": "fender-stratocaster-updated",
                "description": "Updated description for this classic guitar.",
                "price": "1399.99",
                "stock": 15,
                "is_active": True,
                "image_url": "https://cdn.example.com/products/fender-stratocaster-updated.jpg",
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T13:00:00Z",
            },
            response_only=True,
        ),
        OpenApiExample(
            "Partial Update Validation Error",
            summary="Example of a validation error for partial update",
            value={
                "price": [
                    "Ensure that there are no more than 10 digits before the decimal point."
                ],
            },
            response_only=True,
        ),
    ],
)
