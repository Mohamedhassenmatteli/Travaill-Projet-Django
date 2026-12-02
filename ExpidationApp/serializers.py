from rest_framework import serializers
from .models import expedition

class ExpidationSerilalizer(serializers.ModelSerializer):
    class Meta:
        model= expedition
        fields = '__all__'
        read_only_fields = ['reference', 'created_at', 'updated_at','entreprise']
        def perform_create(self,serializer):
            serializer.save(entreprise=self.request.user.entreprise)

        def validate_poids_kg(self, value):
            if value <= 0:
                raise serializers.ValidationError("Le poids ne peut pas être négatif.")
            return value
        def validate_entreprise(self,value):
            if value.type_entreprise != 'c':
                raise serializers.ValidationError("Une expédition ne peut être créée que par un chargeur.")
            return value