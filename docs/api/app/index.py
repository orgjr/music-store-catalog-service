from app.serializers import IndexResponseSerializer
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from docs.api.config import internal_server_error_response


index_schema = extend_schema(
    summary="Service Information",
    description="Returns metadata and useful links for the Catalog service",
    tags=["App"],
    responses={
        200: OpenApiResponse(
            response=IndexResponseSerializer,
            description="Service metadata returned successfully",
        ),
        400: OpenApiResponse(description="Bad request - invalid query parameters"),
        404: OpenApiResponse(description="Resource not found"),
        500: internal_server_error_response,
    },
    examples=[
        OpenApiExample(
            "Index Response",
            summary="Example of a successful index response",
            value={
                "name": "Music Store Catalog Service",
                "version": "0.9.0",
                "description": "Provides catalog resources for the Music Store platform",
                "environment": "development",
                "documentation": "/api/v1/redoc/",
                "health": "/api/v1/health/",
            },
            response_only=True,
        ),
    ],
)
