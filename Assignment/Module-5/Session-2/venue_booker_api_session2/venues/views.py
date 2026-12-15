from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Venue
from .serializers import *


# City data
cities = [
    {"name": "Ahmedabad", "state": "Gujarat", "venue_count": 18},
    {"name": "Mumbai", "state": "Maharashtra", "venue_count": 32},
    {"name": "Jaipur", "state": "Rajasthan", "venue_count": 12},
    {"name": "New Delhi", "state": "Delhi", "venue_count": 25},
    {"name": "Bengaluru", "state": "Karnataka", "venue_count": 21},
    {"name": "Varanasi", "state": "Uttar Pradesh", "venue_count": 8},
]

# Show all cities
class CityListView(APIView):
    def get(self, request):
        data = CitySerializer(cities, many=True)
        return Response(data.data)


# Show organisers
class OrganiserListView(APIView):
    def get(self, request):
        users = User.objects.filter(
            username__in=["asha_organiser", "rahul_organiser", "meera_organiser"]
        )

        data = OrganiserSerializer(users, many=True)
        return Response(data.data)

# Show all venues and add new venue
class VenueListCreateView(APIView):

    def get(self, request):
        venues = Venue.objects.all()
        data = VenueSerializer(venues, many=True)
        return Response(data.data)

    def post(self, request):
        data = VenueSerializer(data=request.data)

        if data.is_valid():
            data.save()
            return Response(data.data, status=201)

        return Response(data.errors, status=400)

# Get, update and delete one venue
class VenueDetailView(APIView):

    def get(self, request, pk):
        venue = get_object_or_404(Venue, id=pk)
        data = VenueSerializer(venue)
        return Response(data.data)

    def put(self, request, pk):
        venue = get_object_or_404(Venue, id=pk)
        data = VenueSerializer(venue, data=request.data)

        if data.is_valid():
            data.save()
            return Response(data.data)

        return Response(data.errors, status=400)

    def patch(self, request, pk):
        venue = get_object_or_404(Venue, id=pk)
        data = VenueSerializer(venue, data=request.data, partial=True)

        if data.is_valid():
            data.save()
            return Response(data.data)

        return Response(data.errors, status=400)

    def delete(self, request, pk):
        venue = get_object_or_404(Venue, id=pk)
        venue.delete()
        return Response(status=204)
