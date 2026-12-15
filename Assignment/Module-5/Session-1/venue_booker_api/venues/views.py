from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import CitySerializer, OrganiserSerializer


class CityListView(APIView):
    def get(self, request):
        cities = [
            {"name": "Ahmedabad", "state": "Gujarat", "venue_count": 18},
            {"name": "Mumbai", "state": "Maharashtra", "venue_count": 32},
            {"name": "Jaipur", "state": "Rajasthan", "venue_count": 12},
            {"name": "New Delhi", "state": "Delhi", "venue_count": 25},
            {"name": "Bengaluru", "state": "Karnataka", "venue_count": 21},
            {"name": "Varanasi", "state": "Uttar Pradesh", "venue_count": 8},
        ]

        serializer = CitySerializer(cities, many=True)
        return Response(serializer.data)


class OrganiserListView(APIView):
    def get(self, request):
        # Return the three organiser accounts created in Django admin.
        organisers = User.objects.filter(
            username__in=[
                "asha_organiser",
                "rahul_organiser",
                "meera_organiser",
            ]
        ).order_by("username")

        serializer = OrganiserSerializer(organisers, many=True)
        return Response(serializer.data)
