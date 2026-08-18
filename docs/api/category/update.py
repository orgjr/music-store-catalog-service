from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from category.serializers import CategorySerializer
from docs.api.config import internal_server_error_response, not_found_example


update_schema = extend_schema(
    summary="Update a category",
    description="Fully update an existing category. All required fields must be provided.",
    tags=["Categories"],
    request=CategorySerializer,
    responses={
        200: OpenApiResponse(
            response=CategorySerializer,
            description="Category updated successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid or missing fields",
        ),
        404: OpenApiResponse(
            description="Category not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Update Category Request",
            summary="Example request body for updating a category",
            value={
                "name": "Electric Guitars (Updated)",
                "slug": "electric-guitars-updated",
                "description": "Updated description for this category.",
            },
            request_only=True,
        ),
        OpenApiExample(
            "Update Category Response",
            summary="Example response after successful update",
            value={
                "id": 1,
                "name": "Electric Guitars (Updated)",
                "slug": "electric-guitars-updated",
                "description": "Updated description for this category.",
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T12:30:00Z",
            },
            response_only=True,
        ),
        not_found_example,
    ],
)
