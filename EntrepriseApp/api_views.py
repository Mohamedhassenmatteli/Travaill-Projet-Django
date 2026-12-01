
from rest_framework import viewsets

from EntrepriseApp.models import Enterprise
from EntrepriseApp.serializers import EntrepriseSerilalizer


class EnterpriseViewSet(viewsets.ModelViewSet):
    queryset = Enterprise.objects.all().order_by('-created_at')
    serializer_class = EntrepriseSerilalizer