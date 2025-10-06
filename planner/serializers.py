from rest_framework import serializers
from .models import Destination, Trip, TripDestination, Booking, Itinerary, Tag, Review


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'

class DestinationSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    class Meta:
        model = Destination
        fields = '__all__'

class TripDestinationSerializer(serializers.ModelSerializer):
    destination = DestinationSerializer(read_only=True)
    class Meta:
        model = TripDestination
        fields = '__all__'

class TripSerializer(serializers.ModelSerializer):
    trip_destinations = TripDestinationSerializer(many=True, read_only=True)
    class Meta:
        model = Trip
        fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
