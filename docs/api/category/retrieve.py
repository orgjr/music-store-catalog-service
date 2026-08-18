from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from category.serializers import CategorySerializer
from docs.api.config import internal_server_error_response, not_found_example


retrieve_schema = extend_schema(
    summary="Retrieve a category",
    description="Get detailed information about a specific category by its ID.",
    tags=["Categories"],
    responses={
        200: OpenApiResponse(
            response=CategorySerializer,
            description="Category details returned successfully",
        ),
        400: OpenApiResponse(
            description="Bad request - invalid ID format or query parameters"
        ),
        404: OpenApiResponse(
            description="Category not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Category Detail Response",
            summary="Example of a single category response",
            value={
                "id": 1,
                "name": "Electric Guitars",
                "slug": "electric-guitars",
                "description": "All types of electric guitars and accessories.",
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T12:00:00Z",
            },
            response_only=True,
        ),
        not_found_example,
    ],
)
