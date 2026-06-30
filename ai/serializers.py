from rest_framework import serializers
from .models import AIItinerary


class GenerateItinerarySerializer(serializers.Serializer):
    trip_id = serializers.IntegerField()


class AIItinerarySerializer(serializers.ModelSerializer):

    class Meta:
        model = AIItinerary
        fields = "__all__"