from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from category.serializers import CategorySerializer
from docs.api.config import internal_server_error_response


create_schema = extend_schema(
    summary="Create a category",
    description="Add a new product category. The slug must be unique.",
    tags=["Categories"],
    request=CategorySerializer,
    responses={
        201: OpenApiResponse(
            response=CategorySerializer,
            description="Category created successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid or missing fields",
        ),
        404: OpenApiResponse(description="Related resource not found"),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Create Category Request",
            summary="Example request body for creating a category",
            value={
                "name": "Acoustic Guitars",
                "slug": "acoustic-guitars",
                "description": "Acoustic and classical guitars.",
            },
            request_only=True,
        ),
        OpenApiExample(
            "Create Category Response",
            summary="Example response after successful creation",
            value={
                "id": 3,
                "name": "Acoustic Guitars",
                "slug": "acoustic-guitars",
                "description": "Acoustic and classical guitars.",
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T12:00:00Z",
            },
            response_only=True,
        ),
        OpenApiExample(
            "Create Category Validation Error",
            summary="Example of a validation error response",
            value={
                "name": ["This field is required."],
                "slug": ["Category with this slug already exists."],
            },
            response_only=True,
        ),
    ],
)
