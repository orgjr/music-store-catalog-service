from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from category.serializers import CategorySerializer
from docs.api.config import internal_server_error_response


partial_update_schema = extend_schema(
    summary="Partially update a category",
    description="Partially update an existing category. Only provided fields will be modified.",
    tags=["Categories"],
    request=CategorySerializer,
    responses={
        200: OpenApiResponse(
            response=CategorySerializer,
            description="Category partially updated successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid data provided",
        ),
        404: OpenApiResponse(
            description="Category not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Partial Update Category Request",
            summary="Example request body for partially updating a category",
            value={
                "description": "New and updated description for electric guitars.",
            },
            request_only=True,
        ),
        OpenApiExample(
            "Partial Update Category Response",
            summary="Example response after successful partial update",
            value={
                "id": 1,
                "name": "Electric Guitars (Updated)",
                "slug": "electric-guitars-updated",
                "description": "New and updated description for electric guitars.",
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T13:00:00Z",
            },
            response_only=True,
        ),
        OpenApiExample(
            "Partial Update Validation Error",
            summary="Example of a validation error for partial update",
            value={
                "slug": ["Category with this Slug already exists."],
            },
            response_only=True,
        ),
    ],
)
