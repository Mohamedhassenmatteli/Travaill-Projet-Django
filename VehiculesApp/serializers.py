from rest_framework import serializers
from .models import vehicules

class VehiculeSerializer(serializers.ModelSerializer):
    class Meta:
        model = vehicules
        fields = '__all__'
        read_only_fields = ['pk','created_at', 'updated_at','entreprise']

        def  validate_capacite_kg(self, value):
            if value <= 0:
                raise serializers.ValidationError("La capacité ne peut pas être négative.")
            return value
        def validate_entreprise(self,value):
            if value.type_entreprise != 't':
                raise serializers.ValidationError("Un véhicule ne peut être créé que par un transporteur.")
            return value
        
