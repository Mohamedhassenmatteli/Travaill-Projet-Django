from rest_framework import serializers
from OffreApp.models import offre

class OffreSerializer(serializers.ModelSerializer):
    class Meta:
        model = offre
        read_only_fields = ['pk','created_at', 'updated_at']
        fields = '__all__'
    def validate_delais_jour(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le delais ne peut pas être négatif.")
        return value
    def  validate_transporteur(self,value):
        if value.type_entreprise != 't':
            raise serializers.ValidationError("Une offre ne peut être faite que par un transporteur.")
        return value
    def validate_vehicule(self,value):
        if value.entreprise_id != self.initial_data.get('transporteur'):
            raise serializers.ValidationError("Le véhicule associé à une offre doit appartenir à la même entreprise que le transporteur de l'offre.")
        return value
    