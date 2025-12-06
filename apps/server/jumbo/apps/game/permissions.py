from rest_framework.permissions import BasePermission, IsAuthenticated, SAFE_METHODS
from rest_framework.exceptions import ValidationError

from jumbo.apps.game.models import Game


class IsReadOnly(BasePermission):
    """Only allow read operations."""

    def has_permission(self, request, view):
        return request.method in SAFE_METHODS


class IsOwnerOrReadOnly(BasePermission):
    """Allows the owner to edit/delete but other users to only read."""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.user == request.user or request.user.is_superuser


class IsGameOwnerOrReadOnly(BasePermission):
    """Allows a related Game owner to update the object."""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.game.user == request.user or request.user.is_superuser


class IsPropCreator(BasePermission):
    """If a game has limited prop creators, only allow posts from that list."""

    def has_permission(self, request, view):
        if request.method != "POST":
            return True

        game_id = request.data.get("game", None)
        user = request.user
        if not user.is_authenticated:
            return False
        try:
            game = Game.objects.get(id=game_id)
        except:
            raise ValidationError({"game": "Could not find game"})

        if game.prop_creators.count() > 0 and user not in game.prop_creators.all():
            return False
        return True
