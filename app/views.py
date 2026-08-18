from django.conf import settings
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response

from app.serializers import HealthResponseSerializer, IndexResponseSerializer
from docs.api.app.health import health_schema
from docs.api.app.index import index_schema


@index_schema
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


@health_schema
@api_view(["GET"])
def health(request):
    uptime = timezone.localtime() - settings.TIMESTAMP
    health_check = HealthResponseSerializer(
        {
            "status": 200,
            "timestamp": settings.TIMESTAMP,
            "uptime_seconds": uptime.total_seconds(),
        }
    )

    return Response(health_check.data)
