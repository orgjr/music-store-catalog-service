from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema, extend_schema_view
from rest_framework.viewsets import ModelViewSet

from .models import Comment
from .serializers import CommentSerializer


@extend_schema_view(
    list=extend_schema(
        summary="List comments",
        description="Retrieve a paginated list of all comments across all products.",
        tags=["Comments"],
        responses={
            200: OpenApiResponse(
                response=CommentSerializer(many=True),
                description="A paginated list of comments",
            ),
            400: OpenApiResponse(description="Bad request - invalid query parameters"),
            404: OpenApiResponse(description="No comments found for the given criteria"),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Comment List Response",
                summary="Example of a paginated comment list",
                value=[
                    {
                        "id": 1,
                        "product": 1,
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
                        "product": 1,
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
    ),
    create=extend_schema(
        summary="Create a comment",
        description="Add a new comment to a product. The rating must be between 1 and 5.",
        tags=["Comments"],
        responses={
            201: OpenApiResponse(
                response=CommentSerializer,
                description="Comment created successfully",
            ),
            400: OpenApiResponse(
                description="Validation error - invalid or missing fields",
            ),
            404: OpenApiResponse(description="Related resource not found"),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Create Comment Request",
                summary="Example request body for creating a comment",
                value={
                    "product": 1,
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
                    "product": 1,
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
    ),
    retrieve=extend_schema(
        summary="Retrieve a comment",
        description="Get detailed information about a specific comment by its ID.",
        tags=["Comments"],
        responses={
            200: OpenApiResponse(
                response=CommentSerializer,
                description="Comment details returned successfully",
            ),
            400: OpenApiResponse(description="Bad request - invalid ID format or query parameters"),
            404: OpenApiResponse(
                description="Comment not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Comment Detail Response",
                summary="Example of a single comment response",
                value={
                    "id": 1,
                    "product": 1,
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
            OpenApiExample(
                "Comment Not Found",
                summary="Example of a not found error",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
    update=extend_schema(
        summary="Update a comment",
        description="Fully update an existing comment. All required fields must be provided.",
        tags=["Comments"],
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
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Update Comment Request",
                summary="Example request body for updating a comment",
                value={
                    "product": 1,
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
                    "product": 1,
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
            OpenApiExample(
                "Update Comment Not Found",
                summary="Example of updating a non-existent comment",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
    partial_update=extend_schema(
        summary="Partially update a comment",
        description="Partially update an existing comment. Only provided fields will be modified.",
        tags=["Comments"],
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
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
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
                    "product": 1,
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
    ),
    destroy=extend_schema(
        summary="Delete a comment",
        description="Remove a comment from the system by its ID.",
        tags=["Comments"],
        responses={
            204: OpenApiResponse(description="Comment deleted successfully (no content)"),
            400: OpenApiResponse(description="Bad request - invalid ID format"),
            404: OpenApiResponse(
                description="Comment not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Delete Comment Response",
                summary="Example of a successful deletion (no content)",
                value=None,
                response_only=True,
            ),
            OpenApiExample(
                "Delete Comment Not Found",
                summary="Example of deleting a non-existent comment",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
)
class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
