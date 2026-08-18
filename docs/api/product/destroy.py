from drf_spectacular.utils import OpenApiResponse, extend_schema

from docs.api.config import (
    delete_no_content_example,
    internal_server_error_response,
    not_found_example,
)


destroy_schema = extend_schema(
    summary="Delete a product",
    description="Remove a product from the catalog by its slug.",
    tags=["Products"],
    responses={
        204: OpenApiResponse(description="Product deleted successfully (no content)"),
        400: OpenApiResponse(description="Bad request - invalid ID format"),
        404: OpenApiResponse(
            description="Product not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        delete_no_content_example,
        not_found_example,
    ],
)
