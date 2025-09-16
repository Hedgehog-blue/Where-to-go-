from django.urls import path
from . import views

app_name = "places"   # <-- important

urlpatterns = [
    path("", views.index, name="index"),
    path("all_places/", views.all_places, name="all_places"),
    path("all_places/add/", views.add_place, name="add_place"),
    path("all_places/<int:place_id>/", views.detail_place, name="detail_place"),
    path("random/", views.random_place, name="random_place"),
]