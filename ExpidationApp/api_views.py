
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from config.permission import IsChargeur, IsOwnerEntrepriseOrAdmin

from ExpidationApp.models import expedition
from ExpidationApp.serializers import ExpidationSerilalizer


class ExpidationViewSet(viewsets.ModelViewSet):
    queryset = expedition.objects.all().order_by('-created_at')
    serializer_class = ExpidationSerilalizer

    def get_permissions(self):
        if self.action =="create":
            return [IsAuthenticated(),IsChargeur()]
        if self.action =="update" or self.action =="partial_update" or self.action =="destroy":
            return [IsAuthenticated(),IsOwnerEntrepriseOrAdmin()]
        return [IsAuthenticated()]
        