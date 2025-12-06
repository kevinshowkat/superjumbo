"""
Tests for API request validation.

The Game API has some extra constraints that make things a bit more complicated:
    - Wagers can't be placed if you've bet too many points already.
    - Props need a valid configuration.
These test cases ensures that we properly validate those items.
"""
from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APIClient

from jumbo.apps.game.models import Game, Prop, Wager
from jumbo.apps.users.models import Group


class ApiValidationTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="test")
        self.game = Game.objects.create(
            name="Test", user=self.user, end_time=timezone.now()
        )
        self.client.force_authenticate(self.user)


class PropApiValidationTestCase(ApiValidationTestCase):
    """Ensure proper validation of props."""

    def test_invalid_config(self):
        """When creating a prop, the configuration must be parsable."""
        response = self.client.post(
            "/api/props",
            {"config": {"foo": "bar"}, "prop_type": "hrd", "game": self.game.pk},
            format="json",
        )
        self.assertEqual(response.status_code, 400)


class WagerApiValidationTestCase(ApiValidationTestCase):
    """Ensure that wagers are properly validated."""

    def setUp(self):
        super().setUp()
        self.group = Group.objects.create(name="test_group")
        self.user.profile.group = self.group
        self.user.profile.save()

        self.prop1 = Prop.objects.create_hardcoded(
            prompt="Prop 1", game=self.game, user=self.user
        )
        self.prop2 = Prop.objects.create_hardcoded(
            prompt="Prop 1", game=self.game, user=self.user
        )
        self.wager1 = Wager.objects.create(
            prediction=True,
            prop=self.prop1,
            amount=75,
            user=self.user,
            group=self.group,
        )

    def test_create_wager_total_too_high(self):
        """Ensure user betting caps are enforced when creating a new wager."""
        # We already have a wager for 75, so another 75 will put us over the top.
        response = self.client.post(
            "/api/wagers", {"prediction": True, "prop": self.prop2.pk, "amount": 75}
        )
        self.assertEqual(response.status_code, 400)

    def test_update_wager_total_too_high(self):
        """Ensure user betting caps are enforced when updating a wager."""
        # This is a valid bet since we stay under cap.
        wager2 = Wager.objects.create(
            prediction=True, prop=self.prop2, amount=10, user=self.user
        )

        # Try to get sneaky with the update.
        response = self.client.patch(f"/api/wagers/{wager2.id}", {"amount": 100})
        self.assertEqual(response.status_code, 400)

    def test_update_wager_doesnt_double_count(self):
        """We shouldn't double count a wager when calcualting the cap"""
        # This is a valid bet since we stay under cap.
        wager2 = Wager.objects.create(
            prediction=True, prop=self.prop2, amount=10, user=self.user
        )

        # If we're counting the old one and the new one this would put us over.
        # However, we should only count the new one.
        response = self.client.patch(f"/api/wagers/{wager2.id}", {"amount": 20})
        self.assertEqual(response.status_code, 200)

    def test_wager_pot_increases_with_group(self):
        """If you're part of a larger group you should get a larger pot."""
        # Only 1 person in the group? Limit to 100 points.
        response = self.client.post(
            "/api/wagers", {"prediction": True, "prop": self.prop2.pk, "amount": 75}
        )
        self.assertEqual(response.status_code, 400)

        # Another person joins the group
        user2 = User.objects.create_user(username="user2")
        user2.profile.group = self.group
        user2.profile.save()

        response = self.client.post(
            "/api/wagers", {"prediction": True, "prop": self.prop2.pk, "amount": 75}
        )
        self.assertEqual(response.status_code, 201)

