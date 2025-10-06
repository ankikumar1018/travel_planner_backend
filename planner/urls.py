import debug_toolbar

from django.conf import settings
from django.urls import include, path
from .views import (
    DestinationList, DestinationDetail,
    TripList, TripDetail,
    BookingList, BookingDetail
)


urlpatterns = [
    path("destinations/", DestinationList.as_view(), name="destination-list"),
    path("destinations/<int:pk>/", DestinationDetail.as_view(), name="destination-detail"),

    path("trips/", TripList.as_view(), name="trip-list"),
    path("trips/<int:pk>/", TripDetail.as_view(), name="trip-detail"),

    path("bookings/", BookingList.as_view(), name="booking-list"),
    path("bookings/<int:pk>/", BookingDetail.as_view(), name="booking-detail"),
]

if settings.DEBUG:
    urlpatterns += [path("__debug__/", include(debug_toolbar.urls))]