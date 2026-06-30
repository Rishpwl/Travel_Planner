from django.db import models

from trips.models import Trip


class AIItinerary(models.Model):

    trip = models.OneToOneField(

        Trip,

        on_delete=models.CASCADE

    )

    itinerary = models.TextField()

    generated_at = models.DateTimeField(

        auto_now_add=True

    )