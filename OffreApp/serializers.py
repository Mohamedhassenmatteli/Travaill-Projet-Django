from rest_framework import serializers
from OffreApp.models import offre
from config.permission import  IsOwnerEntrepriseOrAdmin, IsTransporteur
from rest_framework.permissions import IsAuthenticated
class OffreSerializer(serializers.ModelSerializer):
    class Meta:
        model = offre
        read_only_fields = ['pk','created_at', 'updated_at', 'transporteur']
        fields = '__all__'
    def validate_delais_jour(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le delais ne peut pas être négatif.")
        return value
    def  validate_transporteur(self,value):
        if value.type_entreprise != 't':
            raise serializers.ValidationError("Une offre ne peut être faite que par un transporteur.")
        return value
    def validate_vehicule(self,vehicule):
        user = self.context['request'].user
        if self.context['request'].user != user.entreprise:
            raise serializers.ValidationError("Vous ne pouvez pas utiliser un véhicule qui ne vous appartient pas.")
        return vehicule
    def get_permission(self):
        if self.action== "create":
            return [IsAuthenticated(),IsTransporteur()]
        if self.action =="update" or self.action =="partial_update" or self.action =="destroy":
            return [IsAuthenticated(),IsOwnerEntrepriseOrAdmin()]
        return [IsAuthenticated()]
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
    