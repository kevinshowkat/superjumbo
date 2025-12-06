from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.db.models import Q
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from jumbo.apps.users.serializers import (
    UserSerializer,
    GroupSerializer,
    ExtendedProfileSerializer,
    ReferralSerializer,
)
from jumbo.apps.users.models import Group, Profile
from jumbo.apps.users.permissions import IsOwnerOrReadOnly, IsOwner
from jumbo.apps.push.utils import send_notification


class GroupViewSet(viewsets.ModelViewSet):
    serializer_class = GroupSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def get_queryset(self):
        query = Q(private=False)
        if self.request.user.is_authenticated:
            query = query | Q(user=self.request.user)
            if self.request.user.profile.group is not None:
                query = query | Q(id=self.request.user.profile.group.id)
        return Group.objects.filter(query)

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)

    @action(detail=True, methods=["POST"], permission_classes=[IsAuthenticated])
    def join(self, request, pk=None):
        group = self.get_object()

        if "username" not in request.data:
            profile = self.request.user.profile
        else:
            user = get_object_or_404(User, username=request.data["username"])
            profile = user.profile

        if profile.user != self.request.user and (
            group.user is not None and self.request.user != group.user
        ):
            raise PermissionDenied("Only owners can add others")

        if profile.group == group:
            return Response(status=204)

        profile.group = group
        profile.save()

        if profile.user != self.request.user:
            # Send a notification if someone else adds you to a group.
            send_notification(
                profile.user,
                f"You've been added to {group.name}",
                f"You've been added to the group {group.name}. Go play a game with them!",
            )
        return Response(status=204)

    @action(detail=True, methods=["POST"], permission_classes=[IsAuthenticated])
    def leave(self, request, pk=None):
        group = self.get_object()

        if "userId" not in request.data:
            profile = self.request.user.profile
        else:
            user = get_object_or_404(User, id=request.data["userId"])
            profile = user.profile

        if profile not in group.users.all():
            return Response({"error": "User is not part of group"}, status=400)

        if profile.user != self.request.user and (
            group.user is not None and self.request.user != group.user
        ):
            raise PermissionDenied("Only owners can remove others")

        profile.group = None
        profile.save()
        return Response(status=204)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    filterset_fields = {"username": ["contains"]}

    @action(detail=False, methods=["GET"])
    def current(self, request, pk=None):
        if not request.user.is_authenticated:
            return Response(status=204)
        return Response(self.get_serializer(request.user).data, status=200)


class UserProfileViewSet(viewsets.ModelViewSet):
    serializer_class = ExtendedProfileSerializer
    permission_classes = [IsOwner]

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Profile.objects.filter(user=self.request.user)
        return Profile.objects.none()


class ReferralViewSet(viewsets.ModelViewSet):
    serializer_class = ReferralSerializer
