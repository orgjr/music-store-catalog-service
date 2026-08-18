from comment.serializers import CommentSerializer
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import (
    bad_request_invalid_query_response,
    internal_server_error_response,
)


list_schema = extend_schema(
    summary="List comments",
    description="Retrieve a paginated list of all comments across all products.",
    tags=["Comments"],
    responses={
        200: OpenApiResponse(
            response=CommentSerializer(many=True),
            description="A paginated list of comments",
        ),
        400: bad_request_invalid_query_response,
        404: OpenApiResponse(description="No comments found for the given criteria"),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Comment List Response",
            summary="Example of a paginated comment list",
            value=[
                {
                    "id": 1,
                    "product": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                    "author_name": "John Doe",
                    "email": "john@example.com",
                    "body": "Amazing guitar! Highly recommended.",
                    "rating": 5,
                    "is_approved": True,
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:00:00Z",
                },
                {
                    "id": 2,
                    "product": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                    "author_name": "Jane Smith",
                    "email": "jane@example.com",
                    "body": "Good quality, but the price is a bit high.",
                    "rating": 4,
                    "is_approved": False,
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:00:00Z",
                },
            ],
            response_only=True,
        ),
    ],
)
