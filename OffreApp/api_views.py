from rest_framework import viewsets

from OffreApp.models import offre
from rest_framework.permissions import IsAuthenticated
from OffreApp.serializers import OffreSerializer
from config.permission import  IsTransporteur
class OffreViewSet(viewsets.ModelViewSet):
    owner_field = 'transporteur'
    queryset = offre.objects.all().order_by('-created_at')
    serializer_class = OffreSerializer
    def perform_create(self,serializer):
            serializer.save(transporteur=self.context['request'].user.entreprise)
    def get_queryset(self):
            user = self.context['request'].user
            queryset = super().get_queryset().order_by('-created_at')
            if user.role == "admin":
                return queryset
            if user.role == "t":
                return queryset.filter(transporteur=user.entreprise)
            if user.role == "c":
                return queryset.filter(expidation__entreprise=user.entreprise)
            return queryset.none()