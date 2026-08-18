from comment.serializers import CommentSerializer
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response, not_found_example


retrieve_schema = extend_schema(
    summary="Retrieve a comment",
    description="Get detailed information about a specific comment by its ID.",
    tags=["Comments"],
    responses={
        200: OpenApiResponse(
            response=CommentSerializer,
            description="Comment details returned successfully",
        ),
        400: OpenApiResponse(
            description="Bad request - invalid ID format or query parameters"
        ),
        404: OpenApiResponse(
            description="Comment not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Comment Detail Response",
            summary="Example of a single comment response",
            value={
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
            response_only=True,
        ),
        not_found_example,
    ],
)
