from celery import shared_task

from trips.models import Trip

from .models import AIItinerary

from .services import generate_itinerary


@shared_task
def generate_itinerary_task(trip_id):

    print("Worker Started")

    trip = Trip.objects.get(id=trip_id)

    itinerary = generate_itinerary(trip)

    AIItinerary.objects.update_or_create(

        trip=trip,

        defaults={

            "itinerary":itinerary

        }

    )

    print("Worker Finished")