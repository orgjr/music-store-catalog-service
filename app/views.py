from django.conf import settings
from django.utils import timezone
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema
from rest_framework.decorators import api_view
from rest_framework.response import Response

from app.serializers import HealthResponseSerializer, IndexResponseSerializer


@extend_schema(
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
        500: OpenApiResponse(description="Internal server error - unexpected failure"),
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
@api_view(["GET"])
def index(request):
    app_index = IndexResponseSerializer(
        {
            "name": "Music Store Catalog Service",
            "version": "0.9.0",
            "description": "Provides catalog resources for the Music Store platform",
            "environment": settings.ENV,
            "documentation": "/api/v1/redoc/",
            "health": "/api/v1/health/",
        }
    )
    return Response(app_index.data)


@extend_schema(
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
        500: OpenApiResponse(description="Internal server error - unexpected failure"),
    },
    examples=[
        OpenApiExample(
            "Health Response",
            summary="Example of a successful health check response",
            value={
                "status": 200,
                "timestamp": "2026-07-15T12:00:00Z",
                "uptime": 3600,
            },
            response_only=True,
        ),
    ],
)
@api_view(["GET"])
def health(request):
    uptime = (timezone.now()) - settings.TIMESTAMP
    health_check = HealthResponseSerializer(
        {
            "status": 200,
            "timestamp": settings.TIMESTAMP,
            "uptime": int(uptime.seconds),
        }
    )

    return Response(health_check.data)
