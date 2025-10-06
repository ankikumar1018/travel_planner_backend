from django.contrib import admin

from .models import Tag, Destination, Trip, TripDestination, Booking, Itinerary, Review

admin.site.register(Tag)
admin.site.register(Destination)
admin.site.register(Trip)
admin.site.register(TripDestination)
admin.site.register(Booking)
admin.site.register(Itinerary)
admin.site.register(Review)
