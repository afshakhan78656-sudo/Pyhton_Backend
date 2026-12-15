from django.contrib import admin
from django.urls import path
from venues.views import CityListView, OrganiserListView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/cities/", CityListView.as_view(), name="city-list"),
    path("api/organisers/", OrganiserListView.as_view(), name="organiser-list"),
]
