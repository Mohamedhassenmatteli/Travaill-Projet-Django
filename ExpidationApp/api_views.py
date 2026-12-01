
from rest_framework import viewsets

from ExpidationApp.models import expedition
from ExpidationApp.serializers import ExpidationSerilalizer


class ExpidationViewSet(viewsets.ModelViewSet):
    queryset = expedition.objects.all().order_by('-created_at')
    serializer_class = ExpidationSerilalizer