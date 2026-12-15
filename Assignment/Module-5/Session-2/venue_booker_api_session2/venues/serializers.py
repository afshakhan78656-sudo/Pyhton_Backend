from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Venue

class CitySerializer(serializers.Serializer):
    name = serializers.CharField()
    state = serializers.CharField()
    venue_count = serializers.IntegerField()

class OrganiserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]

class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = "__all__"

    def validate_capacity(self, value):
        if value < 10:
            raise serializers.ValidationError("Minimum capacity is 10")
        return value

    def validate_price_per_day(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0")
        return value
