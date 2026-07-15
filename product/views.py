from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema, extend_schema_view
from rest_framework.viewsets import ModelViewSet

from .models import Product
from .serializers import ProductSerializer


@extend_schema_view(
    list=extend_schema(
        summary="List products",
        description="Retrieve a paginated list of all active products.",
        tags=["Products"],
        responses={
            200: OpenApiResponse(
                response=ProductSerializer(many=True),
                description="A paginated list of products",
            ),
            400: OpenApiResponse(description="Bad request - invalid query parameters"),
            404: OpenApiResponse(description="No products found for the given criteria"),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Product List Response",
                summary="Example of a paginated product list",
                value=[
                    {
                        "id": 1,
                        "category": 1,
                        "name": "Fender Stratocaster",
                        "slug": "fender-stratocaster",
                        "description": "Classic electric guitar with versatile tone.",
                        "price": "1499.99",
                        "stock": 10,
                        "is_active": True,
                        "created_at": "2026-07-15T12:00:00Z",
                        "updated_at": "2026-07-15T12:00:00Z",
                    },
                    {
                        "id": 2,
                        "category": 1,
                        "name": "Gibson Les Paul",
                        "slug": "gibson-les-paul",
                        "description": "Iconic electric guitar with rich sound.",
                        "price": "2499.99",
                        "stock": 5,
                        "is_active": True,
                        "created_at": "2026-07-15T12:00:00Z",
                        "updated_at": "2026-07-15T12:00:00Z",
                    },
                ],
                response_only=True,
            ),
        ],
    ),
    create=extend_schema(
        summary="Create a product",
        description="Add a new product to the catalog. All required fields must be provided.",
        tags=["Products"],
        responses={
            201: OpenApiResponse(
                response=ProductSerializer,
                description="Product created successfully",
            ),
            400: OpenApiResponse(
                description="Validation error - invalid or missing fields",
            ),
            404: OpenApiResponse(description="Related resource not found"),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Create Product Request",
                summary="Example request body for creating a product",
                value={
                    "category": 1,
                    "name": "Fender Stratocaster",
                    "slug": "fender-stratocaster",
                    "description": "Classic electric guitar with versatile tone.",
                    "price": "1499.99",
                    "stock": 10,
                    "is_active": True,
                },
                request_only=True,
            ),
            OpenApiExample(
                "Create Product Response",
                summary="Example response after successful creation",
                value={
                    "id": 1,
                    "category": 1,
                    "name": "Fender Stratocaster",
                    "slug": "fender-stratocaster",
                    "description": "Classic electric guitar with versatile tone.",
                    "price": "1499.99",
                    "stock": 10,
                    "is_active": True,
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:00:00Z",
                },
                response_only=True,
            ),
            OpenApiExample(
                "Create Product Validation Error",
                summary="Example of a validation error response",
                value={
                    "name": ["This field is required."],
                    "price": ["A valid number is required."],
                    "category": ["Invalid pk \"abc\" - object does not exist."],
                },
                response_only=True,
            ),
        ],
    ),
    retrieve=extend_schema(
        summary="Retrieve a product",
        description="Get detailed information about a specific product by its ID.",
        tags=["Products"],
        responses={
            200: OpenApiResponse(
                response=ProductSerializer,
                description="Product details returned successfully",
            ),
            400: OpenApiResponse(description="Bad request - invalid ID format or query parameters"),
            404: OpenApiResponse(
                description="Product not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Product Detail Response",
                summary="Example of a single product response",
                value={
                    "id": 1,
                    "category": 1,
                    "name": "Fender Stratocaster",
                    "slug": "fender-stratocaster",
                    "description": "Classic electric guitar with versatile tone.",
                    "price": "1499.99",
                    "stock": 10,
                    "is_active": True,
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:00:00Z",
                },
                response_only=True,
            ),
            OpenApiExample(
                "Product Not Found",
                summary="Example of a not found error",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
    update=extend_schema(
        summary="Update a product",
        description="Fully update an existing product. All required fields must be provided.",
        tags=["Products"],
        responses={
            200: OpenApiResponse(
                response=ProductSerializer,
                description="Product updated successfully",
            ),
            400: OpenApiResponse(
                description="Validation error - invalid or missing fields",
            ),
            404: OpenApiResponse(
                description="Product not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Update Product Request",
                summary="Example request body for updating a product",
                value={
                    "category": 2,
                    "name": "Fender Stratocaster (Updated)",
                    "slug": "fender-stratocaster-updated",
                    "description": "Updated description for this classic guitar.",
                    "price": "1599.99",
                    "stock": 8,
                    "is_active": True,
                },
                request_only=True,
            ),
            OpenApiExample(
                "Update Product Response",
                summary="Example response after successful update",
                value={
                    "id": 1,
                    "category": 2,
                    "name": "Fender Stratocaster (Updated)",
                    "slug": "fender-stratocaster-updated",
                    "description": "Updated description for this classic guitar.",
                    "price": "1599.99",
                    "stock": 8,
                    "is_active": True,
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T12:30:00Z",
                },
                response_only=True,
            ),
            OpenApiExample(
                "Update Product Not Found",
                summary="Example of updating a non-existent product",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
    partial_update=extend_schema(
        summary="Partially update a product",
        description="Partially update an existing product. Only provided fields will be modified.",
        tags=["Products"],
        responses={
            200: OpenApiResponse(
                response=ProductSerializer,
                description="Product partially updated successfully",
            ),
            400: OpenApiResponse(
                description="Validation error - invalid data provided",
            ),
            404: OpenApiResponse(
                description="Product not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Partial Update Product Request",
                summary="Example request body for partially updating a product",
                value={
                    "price": "1399.99",
                    "stock": 15,
                },
                request_only=True,
            ),
            OpenApiExample(
                "Partial Update Product Response",
                summary="Example response after successful partial update",
                value={
                    "id": 1,
                    "category": 2,
                    "name": "Fender Stratocaster (Updated)",
                    "slug": "fender-stratocaster-updated",
                    "description": "Updated description for this classic guitar.",
                    "price": "1399.99",
                    "stock": 15,
                    "is_active": True,
                    "created_at": "2026-07-15T12:00:00Z",
                    "updated_at": "2026-07-15T13:00:00Z",
                },
                response_only=True,
            ),
            OpenApiExample(
                "Partial Update Validation Error",
                summary="Example of a validation error for partial update",
                value={
                    "price": ["Ensure that there are no more than 10 digits before the decimal point."],
                },
                response_only=True,
            ),
        ],
    ),
    destroy=extend_schema(
        summary="Delete a product",
        description="Remove a product from the catalog by its ID.",
        tags=["Products"],
        responses={
            204: OpenApiResponse(description="Product deleted successfully (no content)"),
            400: OpenApiResponse(description="Bad request - invalid ID format"),
            404: OpenApiResponse(
                description="Product not found",
            ),
            500: OpenApiResponse(description="Internal server error - unexpected failure"),
        },
        examples=[
            OpenApiExample(
                "Delete Product Response",
                summary="Example of a successful deletion (no content)",
                value=None,
                response_only=True,
            ),
            OpenApiExample(
                "Delete Product Not Found",
                summary="Example of deleting a non-existent product",
                value={"detail": "Not found."},
                response_only=True,
            ),
        ],
    ),
)
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
