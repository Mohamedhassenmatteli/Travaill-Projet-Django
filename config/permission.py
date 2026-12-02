from rest_framework import permissions


class IsChargeur(permissions.BasePermission):
    """Autorise uniquement les utilisateurs dont le rôle est « chargeur ».""" 
    message = "Réservé aux chargeurs"

    def has_permission(self,request,view):
        return bool(
            request.user and request.user.is_authenticated and request.user.type_entreprise == 'c'
        )
class IsOwnerEntrepriseOrAdmin(permissions.BasePermission):
    """Accès à un objet réservé à l'entreprise propriétaire (ou à un admin).""" 
    message = "Vous n'êtes pas propriétaire de cette ressource." 

    def has_permission(self,request,view,obj):
        return bool(
            request.user.role =="admin" or obj.entreprise == request.user.entreprise
        )
    