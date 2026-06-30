from django.db import models
from django.conf import settings


class Trip(models.Model):

    TRAVEL_TYPES = (
        ("Solo", "Solo"),
        ("Family", "Family"),
        ("Friends", "Friends"),
        ("Couple", "Couple"),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="trips"
    )

    destination = models.CharField(max_length=100)

    budget = models.IntegerField()

    number_of_days = models.IntegerField()

    travel_type = models.CharField(
        max_length=20,
        choices=TRAVEL_TYPES
    )

    interests = models.TextField()

    start_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.destination} ({self.user.username})"