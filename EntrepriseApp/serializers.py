from rest_framework import viewsets , serializers
from EntrepriseApp.models import Enterprise

class EntrepriseSerilalizer(serializers.ModelSerializer):
    class Meta:
        model = Enterprise
        fields = '__all__'
        read_only_fields = ['pk','created_at', 'update_at']
    def validate_email(self, value):
        if not value:
                raise serializers.ValidationError("L'email ne peut pas etre vide")
        if not value.endswith('@gmail.com'):
                raise serializers.ValidationError("Le domaine accepté est gmail")
