from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from api.models import TestModel,TripDetails
from api.serializers import Testserializer,TripSerializer
from rest_framework.response import Response
# Create your views here.

class TestViewset(ModelViewSet):
    queryset = TestModel.objects.all()
    serializer_class = Testserializer

class TripModelViewset(ModelViewSet):
    serializer_class = TripSerializer

    def get_queryset(self):
        queryset = TripDetails.objects.all()

        status = self.request.query_params.get("status")
        if status:
            queryset = queryset.filter(status=status)

        return queryset


    # http://127.0.0.1:8000/trips/1/status/
    # custom action 
    @action(detail=True, methods=["patch"])
    def status(self, request, pk=None):
        trip = self.get_object()

        new_status = request.data.get("status")

        if new_status not in TripDetails.Status.values:
            return Response(
                {"error": "Invalid status"},
                status=status.HTTP_400_BAD_REQUEST
            )

        trip.status = new_status
        trip.save()

        return Response({"status": trip.status})

#http://127.0.0.1:8000/trips/?status=UPCOMING