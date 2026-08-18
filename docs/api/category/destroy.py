from drf_spectacular.utils import OpenApiResponse, extend_schema

from docs.api.config import (
    delete_no_content_example,
    internal_server_error_response,
    not_found_example,
)


destroy_schema = extend_schema(
    summary="Delete a category",
    description="Remove a category from the catalog by its ID.",
    tags=["Categories"],
    responses={
        204: OpenApiResponse(description="Category deleted successfully (no content)"),
        400: OpenApiResponse(description="Bad request - invalid ID format"),
        404: OpenApiResponse(
            description="Category not found",
        ),
        500: internal_server_error_response,
    },
    examples=[
        delete_no_content_example,
        not_found_example,
    ],
)
