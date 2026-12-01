from rest_framework import viewsets

from ExpidationApp.models import expedition
from VehiculesApp.models import vehicules
from VehiculesApp.serializers import VehiculeSerializer


class VehiculeViewSet(viewsets.ModelViewSet):
    queryset = vehicules.objects.all().order_by('-created_at')
    serializer_class = VehiculeSerializer