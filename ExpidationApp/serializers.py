from rest_framework import serializers
from .models import expedition

class ExpidationSerilalizer(serializers.ModelSerializer):
    class Meta:
        model= expedition
        fields = '__all__'
        read_only_fields = ['reference', 'created_at', 'updated_at','entreprise']

    def validate_poids_kg(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le poids doit être positif.")
        return value

    def validate_entreprise(self, value):
        if value.type_entreprise != 'c':
            raise serializers.ValidationError("Une expédition ne peut être créée que par un chargeur.")
        return value