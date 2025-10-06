# from faker import Faker
# from random import randint, choice
# from django.contrib.auth.models import User
# from .models import Tag, Destination, Trip, TripDestination, Booking, Itinerary


# fake = Faker()

# def seed_data():
#     tags = [Tag.objects.create(name=fake.word()) for _ in range(100)]
#     destinations = []
#     for _ in range(50):
#         dest = Destination.objects.create(
#             name=fake.city(),
#             description=fake.text()
#         )
#         dest.tags.set([choice(tags) for _ in range(randint(1,3))])
#         destinations.append(dest)
#     users = [User.objects.create_user(username=fake.user_name()) for _ in range(200000)]
#     for user in users:
#         for _ in range(randint(1,3)):
#             trip = Trip.objects.create(
#                 user=user,
#                 title=f"{fake.city()} Adventure",
#                 start_date=fake.date_this_year(),
#                 end_date=fake.date_this_year()
#             )
#             for i in range(randint(1,5)):
#                 td = TripDestination.objects.create(
#                     trip=trip,
#                     destination=choice(destinations),
#                     start_date=fake.date_this_year(),
#                     end_date=fake.date_this_year(),
#                     order=i+1
#                 )
#                 for _ in range(randint(0,3)):
#                     Booking.objects.create(
#                         trip_destination=td,
#                         user=choice(users),
#                         status=choice(['confirmed','pending','cancelled'])
#                     )
#             for _ in range(randint(1,5)):
#                 Itinerary.objects.create(
#                     trip=trip,
#                     activity=fake.sentence(),
#                     activity_date=fake.date_this_year()
#                 )

from django.core.management.base import BaseCommand
from faker import Faker
from random import randint, choice
from django.contrib.auth.models import User
from ...models import Tag, Destination, Trip, TripDestination, Booking, Itinerary

fake = Faker()

def chunked_bulk_create(model, objects, chunk_size=5000):
    """Helper for bulk_create in chunks."""
    for i in range(0, len(objects), chunk_size):
        model.objects.bulk_create(objects[i:i+chunk_size], batch_size=chunk_size)

def seed_data():
    print("Seeding started...")

    # ---------------- CLEAN OLD DATA ----------------
    print("Cleaning old data...")
    Booking.objects.all().delete()
    Itinerary.objects.all().delete()
    TripDestination.objects.all().delete()
    Trip.objects.all().delete()
    Destination.objects.all().delete()
    Tag.objects.all().delete()
    User.objects.exclude(is_superuser=True).delete()

    # ---------------- TAGS ----------------
    print("Creating Tags...")
    tags = [Tag(name=fake.unique.word()) for _ in range(100)]
    chunked_bulk_create(Tag, tags)
    tags = list(Tag.objects.all())

    # ---------------- DESTINATIONS ----------------
    print("Creating Destinations...")
    destinations = [Destination(name=fake.unique.city(), description=fake.text()) for _ in range(50)]
    chunked_bulk_create(Destination, destinations)
    destinations = list(Destination.objects.all())

    for dest in destinations:
        dest.tags.set([choice(tags) for _ in range(randint(1, 3))])

    # ---------------- USERS ----------------
    print("Creating Users...")
    total_users = 20000   # scale up for millions
    users = [User(username=f"user_{i}") for i in range(total_users)]
    # ✅ guaranteed unique usernames
    chunked_bulk_create(User, users)
    users = list(User.objects.filter(is_superuser=False))

    # ---------------- TRIPS ----------------
    print("Creating Trips...")
    trips = []
    for user in users:
        for _ in range(randint(1, 3)):  # avg 2 trips per user
            trips.append(
                Trip(
                    user=user,
                    title=f"{fake.city()} Adventure",
                    start_date=fake.date_this_year(),
                    end_date=fake.date_this_year(),
                )
            )
    chunked_bulk_create(Trip, trips)
    trips = list(Trip.objects.all())

    # ---------------- TRIP DESTINATIONS ----------------
    print("Creating TripDestinations...")
    trip_destinations = []
    for trip in trips:
        for i in range(randint(1, 4)):
            trip_destinations.append(
                TripDestination(
                    trip=trip,
                    destination=choice(destinations),
                    start_date=fake.date_this_year(),
                    end_date=fake.date_this_year(),
                    order=i + 1,
                )
            )
    chunked_bulk_create(TripDestination, trip_destinations)
    trip_destinations = list(TripDestination.objects.all())

    # ---------------- BOOKINGS ----------------
    print("Creating Bookings...")
    bookings = []
    for td in trip_destinations:
        for _ in range(randint(0, 2)):
            bookings.append(
                Booking(
                    trip_destination=td,
                    user=choice(users),
                    status=choice(["confirmed", "pending", "cancelled"]),
                )
            )
    chunked_bulk_create(Booking, bookings)

    # ---------------- ITINERARIES ----------------
    print("Creating Itineraries...")
    itineraries = []
    for trip in trips:
        for _ in range(randint(1, 3)):
            itineraries.append(
                Itinerary(
                    trip=trip,
                    activity=fake.sentence(),
                    activity_date=fake.date_this_year(),
                )
            )
    chunked_bulk_create(Itinerary, itineraries)

    print("✅ Seeding completed successfully!")

class Command(BaseCommand):
    help = "Dump huge fake records into database using bulk_create"
    
    def handle(self, *args, **options):
        seed_data()
