from rest_framework import permissions

class IsOwner(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit or delete it.
    Supports obj.author (posts) or obj.user (comments).
    """
    def has_object_permission(self, request, view, obj):
        owner = getattr(obj, 'author', getattr(obj, 'user', None))
        return owner == request.user

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to allow read-only access to any user,
    but only allow updates/deletions by the owner of the object.
    Supports obj.author (posts) or obj.user (comments).
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        owner = getattr(obj, 'author', getattr(obj, 'user', None))
        return owner == request.user