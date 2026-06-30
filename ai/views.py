from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from trips.models import Trip

from .serializers import GenerateItinerarySerializer
from .tasks import generate_itinerary_task

from celery.result import AsyncResult

from .models import AIItinerary

from .serializers import AIItinerarySerializer



class GenerateItineraryView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = GenerateItinerarySerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        trip = Trip.objects.filter(
            id=serializer.validated_data["trip_id"],
            user=request.user
        ).first()

        if not trip:

            return Response(
                {
                    "error": "Trip not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        # Send task to Celery
        task = generate_itinerary_task.delay(trip.id)

        return Response(
            {
                "message": "Itinerary generation started successfully.",
                "task_id": task.id
            },
            status=status.HTTP_202_ACCEPTED
        )
        
        
class TaskStatusView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, task_id):

        task = AsyncResult(task_id)

        return Response(
            {
                "task_id": task.id,
                "status": task.status
            }
        )
        
        
class GetItineraryView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, trip_id):

        itinerary = AIItinerary.objects.filter(

            trip__id=trip_id,

            trip__user=request.user

        ).first()

        if not itinerary:

            return Response(

                {

                    "message":"Itinerary not generated yet."

                },

                status=status.HTTP_404_NOT_FOUND

            )

        serializer = AIItinerarySerializer(itinerary)

        return Response(serializer.data)