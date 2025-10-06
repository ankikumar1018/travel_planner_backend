from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

from ...models import Tag, Destination, Trip, TripDestination, Booking, Itinerary

def clear_db():
    print("Deleting Bookings...")
    Booking.objects.all().delete()
    
    print("Deleting TripDestinations...")
    TripDestination.objects.all().delete()
    
    print("Deleting Itineraries...")
    Itinerary.objects.all().delete()
    
    print("Deleting Trips...")
    Trip.objects.all().delete()
    
    print("Deleting Destinations...")
    Destination.objects.all().delete()
    
    print("Deleting Tags...")
    Tag.objects.all().delete()
    
    # print("Deleting Users (except superuser)...")
    # User.objects.exclude(is_superuser=True).delete()
    print("Deleting Users...")
    User.objects.all().delete()
    
    print("Database cleared successfully!")


class Command(BaseCommand):
    help = 'Clears all data from the database.'

    def handle(self, *args, **kwargs):
        clear_db()
        self.stdout.write(self.style.SUCCESS('Database cleared successfully!'))

