from rest_framework import serializers
from .models import Service


class ServiceSerializer(serializers.ModelSerializer):
    business_name = serializers.CharField(source="business.name", read_only=True)

    class Meta:
        model = Service
        fields = ["id", "name", "business", "business_name", "duration_minutes", "price"]

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be more than 0.")
        return value

    def validate_duration_minutes(self, value):
        if value < 5:
            raise serializers.ValidationError("Duration must be at least 5 minutes.")
        return value