from app.serializers import HealthResponseSerializer
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response


health_schema = extend_schema(
    summary="Health Check",
    description="Returns the current health status of the API, including HTTP status code, "
    "server timestamp, and total uptime in seconds.",
    tags=["App"],
    responses={
        200: OpenApiResponse(
            response=HealthResponseSerializer,
            description="Health status information returned successfully",
        ),
        400: OpenApiResponse(description="Bad request - invalid query parameters"),
        404: OpenApiResponse(description="Resource not found"),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Health Response",
            summary="Example of a successful health check response",
            value={
                "status": 200,
                "timestamp": "2026-07-15T12:00:00Z",
                "uptime_seconds": "3600.50",
            },
            response_only=True,
        ),
    ],
)
