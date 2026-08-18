from comment.serializers import CommentSerializer
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response, not_found_example


update_schema = extend_schema(
    summary="Update a comment",
    description="Fully update an existing comment. All required fields must be provided.",
    tags=["Comments"],
    request=CommentSerializer,
    responses={
        200: OpenApiResponse(
            response=CommentSerializer,
            description="Comment updated successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid or missing fields",
        ),
        404: OpenApiResponse(
            description="Comment not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Update Comment Request",
            summary="Example request body for updating a comment",
            value={
                "product": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                "author_name": "John Doe",
                "email": "john_new@example.com",
                "body": "Updated review: still a great guitar!",
                "rating": 4,
            },
            request_only=True,
        ),
        OpenApiExample(
            "Update Comment Response",
            summary="Example response after successful update",
            value={
                "id": 1,
                "product": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                "author_name": "John Doe",
                "email": "john_new@example.com",
                "body": "Updated review: still a great guitar!",
                "rating": 4,
                "is_approved": True,
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T12:30:00Z",
            },
            response_only=True,
        ),
        not_found_example,
    ],
)
