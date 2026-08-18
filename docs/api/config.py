from drf_spectacular.utils import OpenApiExample, OpenApiResponse


internal_server_error_response = OpenApiResponse(
    description="Internal server error - unexpected failure",
)

bad_request_invalid_query_response = OpenApiResponse(
    description="Bad request - invalid query parameters",
)

not_found_example = OpenApiExample(
    "Not Found",
    summary="Example of a not found error",
    value={"detail": "Not found."},
    response_only=True,
)

delete_no_content_example = OpenApiExample(
    "Delete Success",
    summary="Example of a successful deletion (no content)",
    value=None,
    response_only=True,
)
