from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema, extend_schema_view
from rest_framework.viewsets import ModelViewSet

from .models import Category
from .serializers import CategorySerializer


@extend_schema_view(
    list=extend_schema(
        summary="List categories",
        description="Retrieve a paginated list of all product categories.",
        tags=["Categories"],
        responses={
            200: OpenApiResponse(
                response=CategorySerializer(many=True),
                description="A paginated list of categories",
            ),
            400: OpenApiResponse(description="Bad request - invalid query parameters"),
            404: OpenApiResponse(description="No categories found for the given criteria"),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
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
    ),
    create=extend_schema(
        summary="Create a category",
        description="Add a new product category. The slug must be unique.",
        tags=["Categories"],
        responses={
            201: OpenApiResponse(
                response=CategorySerializer,
                description="Category created successfully",
            ),
            400: OpenApiResponse(
                description="Validation error - invalid or missing fields",
            ),
            404: OpenApiResponse(description="Related resource not found"),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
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
    ),
    retrieve=extend_schema(
        summary="Retrieve a category",
        description="Get detailed information about a specific category by its ID.",
        tags=["Categories"],
        responses={
            200: OpenApiResponse(
                response=CategorySerializer,
                description="Category details returned successfully",
            ),
            400: OpenApiResponse(description="Bad request - invalid ID format or query parameters"),
            404: OpenApiResponse(
                description="Category not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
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
            OpenApiExample(
                "Category Not Found",
                summary="Example of a not found error",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
    update=extend_schema(
        summary="Update a category",
        description="Fully update an existing category. All required fields must be provided.",
        tags=["Categories"],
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
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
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
            OpenApiExample(
                "Update Category Not Found",
                summary="Example of updating a non-existent category",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
    partial_update=extend_schema(
        summary="Partially update a category",
        description="Partially update an existing category. Only provided fields will be modified.",
        tags=["Categories"],
        responses={
            200: OpenApiResponse(
                response=CategorySerializer,
                description="Category partially updated successfully",
            ),
            400: OpenApiResponse(
                description="Validation error - invalid data provided",
            ),
            404: OpenApiResponse(
                description="Category not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Partial Update Category Request",
                summary="Example request body for partially updating a category",
                value={
                    "description": "New and updated description for electric guitars.",
                },
                request_only=True,
            ),
            OpenApiExample(
                "Partial Update Category Response",
                summary="Example response after successful partial update",
                value={
                    "id": 1,
                    "name": "Electric Guitars (Updated)",
                    "slug": "electric-guitars-updated",
                    "description": "New and updated description for electric guitars.",
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T13:00:00Z",
                },
                response_only=True,
            ),
            OpenApiExample(
                "Partial Update Validation Error",
                summary="Example of a validation error for partial update",
                value={
                    "slug": ["Category with this Slug already exists."],
                },
                response_only=True,
            ),
        ],
    ),
    destroy=extend_schema(
        summary="Delete a category",
        description="Remove a category from the catalog by its ID.",
        tags=["Categories"],
        responses={
            204: OpenApiResponse(description="Category deleted successfully (no content)"),
            400: OpenApiResponse(description="Bad request - invalid ID format"),
            404: OpenApiResponse(
                description="Category not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Delete Category Response",
                summary="Example of a successful deletion (no content)",
                value=None,
                response_only=True,
            ),
            OpenApiExample(
                "Delete Category Not Found",
                summary="Example of deleting a non-existent category",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
)
class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
