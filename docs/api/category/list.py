from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from category.serializers import CategorySerializer
from docs.api.config import (
    bad_request_invalid_query_response,
    internal_server_error_response,
)


list_schema = extend_schema(
    summary="List categories",
    description="Retrieve a paginated list of all product categories.",
    tags=["Categories"],
    responses={
        200: OpenApiResponse(
            response=CategorySerializer(many=True),
            description="A paginated list of categories",
        ),
        400: bad_request_invalid_query_response,
        404: OpenApiResponse(description="No categories found for the given criteria"),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Category List Response",
            summary="Example of a paginated category list",
            value=[
                {
                    "id": 1,
                    "name": "Electric Guitars",
                    "slug": "electric-guitars",
                    "description": "All types of electric guitars and accessories.",
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:00:00Z",
                },
                {
                    "id": 2,
                    "name": "Drums",
                    "slug": "drums",
                    "description": "Drum kits, cymbals, and percussion instruments.",
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:00:00Z",
                },
            ],
            response_only=True,
        ),
    ],
)
