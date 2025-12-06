from rest_framework.permissions import BasePermission, IsAuthenticated, SAFE_METHODS


class IsOwnerOrReadOnly(BasePermission):
    """Allows the owner to edit/delete but other users to only read."""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.user is None or obj.user == request.user


class IsOwner(BasePermission):
    """Only allows the owner for all operations."""

    def has_object_permission(self, request, view, obj):
        return obj.user is None or obj.user == request.user
