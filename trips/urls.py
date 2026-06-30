from django.urls import path

from .views import (

    TripCreateView,

    TripListView,

    TripDetailView,

    TripUpdateView,

    TripDeleteView

)

urlpatterns = [

    path(
        "create/",
        TripCreateView.as_view()
    ),

    path(
        "",
        TripListView.as_view()
    ),

    path(
        "<int:pk>/",
        TripDetailView.as_view()
    ),

    path(
        "update/<int:pk>/",
        TripUpdateView.as_view()
    ),

    path(
        "delete/<int:pk>/",
        TripDeleteView.as_view()
    ),

]