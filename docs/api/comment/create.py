from comment.serializers import CommentSerializer
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response


create_schema = extend_schema(
    summary="Create a comment",
    description="Add a new comment to a product. The rating must be between 1 and 5.",
    tags=["Comments"],
    request=CommentSerializer,
    responses={
        201: OpenApiResponse(
            response=CommentSerializer,
            description="Comment created successfully",
        ),
        400: OpenApiResponse(
            description="Validation error - invalid or missing fields",
        ),
        404: OpenApiResponse(description="Related resource not found"),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Create Comment Request",
            summary="Example request body for creating a comment",
            value={
                "product": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                "author_name": "John Doe",
                "email": "john@example.com",
                "body": "Amazing guitar! Highly recommended.",
                "rating": 5,
            },
            request_only=True,
        ),
        OpenApiExample(
            "Create Comment Response",
            summary="Example response after successful creation",
            value={
                "id": 1,
                "product": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
                "author_name": "John Doe",
                "email": "john@example.com",
                "body": "Amazing guitar! Highly recommended.",
                "rating": 5,
                "is_approved": False,
                "created_at": "2026-07-15T12:00:00Z",
                "updated_at": "2026-07-15T12:00:00Z",
            },
            response_only=True,
        ),
        OpenApiExample(
            "Create Comment Validation Error",
            summary="Example of a validation error response",
            value={
                "product": ["This field is required."],
                "rating": ["Ensure this value is less than or equal to 5."],
                "email": ["Enter a valid email address."],
            },
            response_only=True,
        ),
    ],
)
