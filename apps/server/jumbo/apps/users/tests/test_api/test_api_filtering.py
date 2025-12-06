from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient

from jumbo.apps.users.models import Group


class GroupApiFilteringTestCase(TestCase):
    """Tests to make sure the group API is properly filtered."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="user")
        self.member = User.objects.create_user(username="member")

    def test_can_see_public(self):
        """Anyone can see a public group."""
        group = Group.objects.create(user=self.user, name="Public")
        response = self.client.get("/api/groups")
        self.assertEqual(len(response.json()), 1)

    def test_hides_private(self):
        """A random user should not be able to see a private group."""
        group = Group.objects.create(user=self.user, name="Public", private=True)
        response = self.client.get("/api/groups")
        self.assertEqual(len(response.json()), 0)

    def test_owner_can_see_private(self):
        """An owner should be able to see a group they created."""
        group = Group.objects.create(user=self.user, name="Public", private=True)
        self.client.force_authenticate(user=self.user)
        response = self.client.get("/api/groups")
        self.assertEqual(len(response.json()), 1)

    def test_member_can_see_private(self):
        """A member should be able to see a group that they are part of."""
        group = Group.objects.create(user=self.user, name="Public", private=True)
        self.member.profile.group = group
        self.member.profile.save()
        self.client.force_authenticate(user=self.member)
        response = self.client.get("/api/groups")
        self.assertEqual(len(response.json()), 1)


class ProfileApiFilteringTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="user")
        self.user2 = User.objects.create_user(username="user2")

    def test_logged_out(self):
        """A logged out user should see no profiles."""
        response = self.client.get("/api/user_profiles")
        self.assertEqual(len(response.json()), 0)

    def test_logged_in(self):
        """A logged in user should see their profile."""
        self.client.force_authenticate(user=self.user)
        response = self.client.get("/api/user_profiles")
        self.assertEqual(len(response.json()), 1)

