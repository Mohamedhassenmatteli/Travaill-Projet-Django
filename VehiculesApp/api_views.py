from rest_framework import viewsets

from ExpidationApp.models import expedition
from VehiculesApp.models import vehicules
from VehiculesApp.serializers import VehiculeSerializer
from rest_framework.permissions import IsAuthenticated
from config.permission import IsTransporteur, IsOwnerEntrepriseOrAdmin

class VehiculeViewSet(viewsets.ModelViewSet):
    queryset = vehicules.objects.all().order_by('-created_at')
    serializer_class = VehiculeSerializer

    def perform_create(self, serializer):
        serializer.save(entreprise=self.request.user.entreprise)
    def get_permissions(self):
        if self.action =="create":
            return [IsAuthenticated(),IsTransporteur()]
        if self.action =="update" or self.action =="partial_update" or self.action =="destroy":
            return [IsAuthenticated(),IsOwnerEntrepriseOrAdmin()]
        if self.action =="offres":
            return [IsAuthenticated(),IsOwnerEntrepriseOrAdmin()]
        return [IsAuthenticated()]