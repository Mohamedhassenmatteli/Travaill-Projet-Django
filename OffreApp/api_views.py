from rest_framework import viewsets

from OffreApp.models import offre

from OffreApp.serializers import OffreSerializer

class OffreViewSet(viewsets.ModelViewSet):
    queryset = offre.objects.all().order_by('-created_at')
    serializer_class = OffreSerializer
