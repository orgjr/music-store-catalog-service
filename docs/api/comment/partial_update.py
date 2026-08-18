from comment.serializers import CommentSerializer
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response


partial_update_schema = extend_schema(
    summary="Partially update a comment",
    description="Partially update an existing comment. Only provided fields will be modified.",
    tags=["Comments"],
    request=CommentSerializer,
    responses={
        200: OpenApiResponse(
            response=CommentSerializer,
            description="Comment partially updated successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid data provided",
        ),
        404: OpenApiResponse(
            description="Comment not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Partial Update Comment Request",
            summary="Example request body for partially updating a comment",
            value={
                "rating": 5,
                "body": "Changed my mind, it is actually perfect!",
            },
            request_only=True,
        ),
        OpenApiExample(
            "Partial Update Comment Response",
            summary="Example response after successful partial update",
            value={
                "id": 1,
                "product": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                "author_name": "John Doe",
                "email": "john_new@example.com",
                "body": "Changed my mind, it is actually perfect!",
                "rating": 5,
                "is_approved": True,
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T13:00:00Z",
            },
            response_only=True,
        ),
        OpenApiExample(
            "Partial Update Validation Error",
            summary="Example of a validation error for partial update",
            value={
                "rating": ["Ensure this value is less than or equal to 5."],
            },
            response_only=True,
        ),
    ],
)
