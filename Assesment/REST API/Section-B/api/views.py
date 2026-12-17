from django.db.models import Count, Sum
from rest_framework import viewsets, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser

from .models import Slot, Booking
from .serializers import SlotSerializer, BookingSerializer
from .permissions import SlotPermission, BookingPermission
from .pagination import SlotPagination


class SlotViewSet(viewsets.ModelViewSet):
    queryset = Slot.objects.all().order_by("date", "id")
    serializer_class = SlotSerializer
    permission_classes = [SlotPermission]
    pagination_class = SlotPagination
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["seats", "date"]
    ordering = ["date", "id"]

    def get_queryset(self):
        queryset = super().get_queryset()
        slot_type = self.request.query_params.get("type")
        if slot_type:
            queryset = queryset.filter(type=slot_type)
        return queryset


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all().order_by("id")
    serializer_class = BookingSerializer
    permission_classes = [BookingPermission]


class SummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        total = Booking.objects.filter(status="booked").aggregate(
            total=Sum("amount")
        )["total"] or 0

        rows = []
        for slot_type, label in Slot.SLOT_TYPES:
            data = Booking.objects.filter(
                status="booked", slot__type=slot_type
            ).aggregate(
                bookings=Count("id"),
                revenue=Sum("amount"),
            )
            rows.append({
                "type": slot_type,
                "bookings": data["bookings"] or 0,
                "revenue": data["revenue"] or 0,
            })

        # Return numeric values (not Decimal strings) in the summary JSON.
        total = float(total)
        for row in rows:
            row["revenue"] = float(row["revenue"])
        return Response({"total": total, "by_type": rows})
