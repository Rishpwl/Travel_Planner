from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.generics import ListAPIView
from rest_framework.generics import RetrieveAPIView
from rest_framework.generics import UpdateAPIView
from rest_framework.generics import DestroyAPIView




from .models import Trip
from .serializers import TripSerializer


class TripCreateView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = TripSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(
                user=request.user
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
class TripListView(ListAPIView):

    serializer_class = TripSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Trip.objects.filter(
            user=self.request.user
        ).order_by("-created_at")

class TripDetailView(RetrieveAPIView):

    serializer_class = TripSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Trip.objects.filter(
            user=self.request.user
        )
        
class TripUpdateView(UpdateAPIView):

    serializer_class = TripSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Trip.objects.filter(
            user=self.request.user
        )
        
        
from rest_framework.generics import DestroyAPIView

class TripDeleteView(DestroyAPIView):

    permission_classes = [IsAuthenticated]

    queryset = Trip.objects.all()

    def get_queryset(self):

        return Trip.objects.filter(
            user=self.request.user
        )