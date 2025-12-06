from django.contrib.auth.models import User
from rest_framework import serializers

from jumbo.apps.users.models import Group, Profile, Referral


class ExtendedProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ("id", "group", "paypal_username", "is_baller", "is_subscriber", "referred_by")
        read_only_fields = ("is_baller", "is_subscriber")


class SimpleGroupSerializer(serializers.ModelSerializer):
    """A simplified version of the group (for related field) that includes only ID and name."""

    class Meta:
        model = Group
        fields = ("id", "name")


class ProfileSerializer(serializers.ModelSerializer):
    group = SimpleGroupSerializer()

    class Meta:
        model = Profile
        fields = ("id", "group", "is_baller", "is_subscriber", "paypal_username", "referred_by")
        read_only_fields = ("is_baller", "is_subscriber")


class UserSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer()

    class Meta:
        model = User
        fields = ("id", "username", "profile")


class SimpleUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("username", "id")


class SimpleProfile(serializers.ModelSerializer):
    """A very simple profile serializer that just includes username and id."""

    username = serializers.StringRelatedField(source="user")

    class Meta:
        model = Profile
        fields = ("id", "username")


class GroupSerializer(serializers.ModelSerializer):

    users = SimpleProfile(many=True, read_only=True)

    class Meta:
        model = Group
        fields = (
            "id",
            "name",
            "users",
            "user",
            "alpha",
            "rewards",
            "scoring",
            "latitude",
            "longitude",
            "thumbnail",
            "private",
        )
        read_only_fields = ("users", "user")

class ReferralSerializer(serializers.ModelSerializer):
    class Meta:
        model = Referral
        fields = ("referred_by", "referred_user", "referral_time")
        read_only_fields = ("referred_by", "referred_user", "referral_time")
