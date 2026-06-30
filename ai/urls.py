from django.urls import path

from .views import GenerateItineraryView,TaskStatusView,GetItineraryView

urlpatterns = [

    path(

        "generate-itinerary/",

        GenerateItineraryView.as_view()

    ),
    
    path( "task-status/<str:task_id>/", TaskStatusView.as_view()),
    
    path(

    "itinerary/<int:trip_id>/",

    GetItineraryView.as_view()

)

]