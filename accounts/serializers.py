from rest_framework import serializers
from .models import User


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User

        fields = [
            "username",
            "email",
            "password",
            "bio",
            "preferred_budget",
            "travel_style"
        ]

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"],
            bio=validated_data.get("bio", ""),
            preferred_budget=validated_data.get(
                "preferred_budget"
            ),
            travel_style=validated_data.get(
                "travel_style",
                ""
            )
        )

        return user
    
class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = [

            "id",

            "username",

            "email",

            "bio",

            "preferred_budget",

            "travel_style"

        ]