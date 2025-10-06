from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination

from .models import Destination, Trip, Booking
from .serializers import DestinationSerializer, TripSerializer, BookingSerializer


# --- Pagination Helper ---
class StandardResultsSetPagination(PageNumberPagination):
    page_size = 5  # default number of records per page
    page_size_query_param = 'page_size'  # client can override page_size in URL
    max_page_size = 200  # maximum allowed page_size (to prevent abuse)


# --- Destination API ---
class DestinationList(APIView):
    def get(self, request):
        paginator = StandardResultsSetPagination()
        queryset = Destination.objects.all().prefetch_related("tags")
        result_page = paginator.paginate_queryset(queryset, request)
        serializer = DestinationSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)


class DestinationDetail(APIView):
    def get(self, request, pk):
        try:
            destination = Destination.objects.prefetch_related("tags").get(pk=pk)
        except Destination.DoesNotExist:
            return Response({"error": "Destination not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = DestinationSerializer(destination)
        return Response(serializer.data)


# --- Trip API ---
class TripList(APIView):
    def get(self, request):
        paginator = StandardResultsSetPagination()
        queryset = Trip.objects.all().select_related("user").prefetch_related("trip_destinations")
        result_page = paginator.paginate_queryset(queryset, request)
        serializer = TripSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)


class TripDetail(APIView):
    def get(self, request, pk):
        try:
            trip = Trip.objects.select_related("user").prefetch_related("trip_destinations").get(pk=pk)
        except Trip.DoesNotExist:
            return Response({"error": "Trip not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = TripSerializer(trip)
        return Response(serializer.data)


# --- Booking API ---
class BookingList(APIView):
    def get(self, request):
        paginator = StandardResultsSetPagination()
        queryset = Booking.objects.all().select_related("trip_destination", "user")
        result_page = paginator.paginate_queryset(queryset, request)
        serializer = BookingSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)


class BookingDetail(APIView):
    def get(self, request, pk):
        try:
            booking = Booking.objects.select_related("trip_destination", "user").get(pk=pk)
        except Booking.DoesNotExist:
            return Response({"error": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = BookingSerializer(booking)
        return Response(serializer.data)
