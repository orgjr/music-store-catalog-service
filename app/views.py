from django.conf import settings
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response

from app.serializers import HealthResponseSerializer, IndexResponseSerializer


# Create your views here.
@api_view(["GET"])
def index(request):
    app_index = IndexResponseSerializer(
        {
            "name": "Catalog service",
            "version": "0.9.0",
            "description": "Provides catalog resources for the Music Store platform",
            "environment": settings.ENV,
            "documentation": None,
            "health": "/api/v1/health/",
        }
    )
    return Response(app_index.data)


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
