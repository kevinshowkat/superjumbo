from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient

from jumbo.apps.users.models import Group, Profile


class GroupApiPermissionsTestCase(TestCase):
    """Tests to make sure the group API permissions are correct."""

    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(username="user1")
        self.user2 = User.objects.create_user(username="user2")
        self.group = Group.objects.create(name="Test Group", user=self.user1)

    def test_prohibit_non_owner_update(self):
        """A non owner should not be able to update a group."""
        self.client.force_authenticate(user=self.user2)
        response = self.client.patch(
            f"/api/groups/{self.group.id}", {"name": "New name"}
        )
        self.assertEqual(response.status_code, 403)

    def test_non_owners_can_join_group(self):
        """A non owner should be able to join."""
        self.client.force_authenticate(user=self.user2)
        response = self.client.post(f"/api/groups/{self.group.id}/join")
        group = Group.objects.get(pk=self.group.pk)
        self.assertIn(self.user2.profile, group.users.all())

    def test_members_can_leave(self):
        """A member should be able to leave the group."""
        self.user2.profile.group = self.group
        self.user2.profile.save()
        self.client.force_authenticate(user=self.user2)
        response = self.client.post(f"/api/groups/{self.group.id}/leave")
        group = Group.objects.get(pk=self.group.pk)
        self.assertNotIn(self.user2.profile, group.users.all())

    def test_owners_can_kick(self):
        """An owner should be able to kick a user."""
        self.user2.profile.group = self.group
        self.user2.profile.save()
        self.client.force_authenticate(user=self.user1)
        response = self.client.post(
            f"/api/groups/{self.group.id}/leave", {"userId": self.user2.id}
        )
        group = Group.objects.get(pk=self.group.pk)
        self.assertNotIn(self.user2.profile, group.users.all())

    def test_non_owner_can_not_kick(self):
        """A non-owner can not kick another member."""
        self.user1.profile.group = self.group
        self.user1.profile.save()
        self.client.force_authenticate(user=self.user2)
        response = self.client.post(
            f"/api/groups/{self.group.id}/leave", {"userId": self.user1.id}
        )
        self.assertEqual(response.status_code, 403)
        group = Group.objects.get(pk=self.group.pk)
        self.assertIn(self.user1.profile, group.users.all())


class ProfilePermissionsTestCase(TestCase):
    """Tests for the user profile permissions."""

    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(username="user1")
        self.user2 = User.objects.create_user(username="user2")

    def test_non_owner_read(self):
        """A non owner should not be able to read another profile."""
        response = self.client.get(f"/api/user_profiles/{self.user1.profile.pk}")
        self.assertEqual(response.status_code, 404)

    def test_owner_edit(self):
        """An owner should be able to edit their profile."""
        self.client.force_authenticate(user=self.user1)
        response = self.client.patch(
            f"/api/user_profiles/{self.user1.profile.pk}", {"paypal_username": "foobar"}
        )
        self.assertEqual(response.status_code, 200)
        profile = Profile.objects.get(user=self.user1)
        self.assertEqual(profile.paypal_username, "foobar")
