from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SlotViewSet, BookingViewSet, SummaryView

router = DefaultRouter()
router.register("slots", SlotViewSet, basename="slot")
router.register("bookings", BookingViewSet, basename="booking")

urlpatterns = [
    path("summary/", SummaryView.as_view(), name="summary"),
    path("", include(router.urls)),
]
