from rest_framework import serializers


class HealthResponseSerializer(serializers.Serializer):
    status = serializers.DecimalField(decimal_places=0, max_digits=3, default=200)
    timestamp = serializers.DateTimeField()
    uptime_seconds = serializers.CharField()


class IndexResponseSerializer(serializers.Serializer):
    name = serializers.CharField()
    version = serializers.CharField()
    description = serializers.CharField()
    environment = serializers.CharField()
    documentation = serializers.CharField()
    health = serializers.CharField()
