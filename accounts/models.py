from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    email = models.EmailField(unique=True)

    profile_picture = models.ImageField(
        upload_to="profile_pictures/",
        blank=True,
        null=True
    )

    bio = models.TextField(blank=True)

    preferred_budget = models.IntegerField(
        null=True,
        blank=True
    )

    travel_style = models.CharField(
        max_length=100,
        blank=True
    )

    USERNAME_FIELD = "email"

    REQUIRED_FIELDS = ["username"]