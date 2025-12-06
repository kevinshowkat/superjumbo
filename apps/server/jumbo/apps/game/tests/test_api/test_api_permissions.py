from unittest import skip
from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APIClient

from jumbo.apps.game.models import Game, Prop, Wager


class ApiPermissionsTestCase(TestCase):
    """Base class for any permissions tests."""

    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(username="user1")
        self.user2 = User.objects.create_user(username="user2")


class GamePermissionsTestCase(ApiPermissionsTestCase):
    """Tests for permissions relating to Games."""

    def setUp(self):
        super().setUp()
        self.game = Game.objects.create(
            name="Test Game", user=self.user1, code="ABC", end_time=timezone.now()
        )

    def test_game_updated_by_owner(self):
        """An owner should be able to update a game."""
        self.client.force_authenticate(user=self.user1)
        response = self.client.patch(f"/api/games/{self.game.id}", {"name": "New name"})
        self.assertEqual(response.status_code, 200)

    def test_game_updated_by_non_owner(self):
        """A non-owner should not be able to update a game."""
        self.client.force_authenticate(user=self.user2)
        response = self.client.patch(f"/api/games/{self.game.id}", {"name": "New name"})
        self.assertEqual(response.status_code, 403)

    def test_owner_should_see_code(self):
        """An owner should be able to see the game code."""
        self.client.force_authenticate(user=self.user1)
        response = self.client.get(f"/api/games/{self.game.id}")
        self.assertEqual(response.json()["code"], "ABC")

    @skip  # Currently codes are exposed globally and enforced on the client side.
    def test_non_owner_should_not_see_code(self):
        """A non-owner should not be able to see the game code."""
        self.client.force_authenticate(user=self.user2)
        response = self.client.get(f"/api/games/{self.game.id}")
        self.assertIsNone(response.json()["code"])


class WagerPermissionsTestCase(ApiPermissionsTestCase):
    """Tests for permissions relating to Wagers."""

    def setUp(self):
        super().setUp()
        self.game = Game.objects.create(
            name="Test Game", user=self.user1, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="Test prompt", user=self.user1, game=self.game
        )
        self.wager = Wager.objects.create(
            prop=self.prop, prediction=True, user=self.user1, amount=0
        )

    def test_wager_updated_by_owner(self):
        """An owner should be able to update a wager."""
        self.client.force_authenticate(user=self.user1)
        response = self.client.patch(f"/api/wagers/{self.wager.id}", {"amount": 10})
        self.assertEqual(response.status_code, 200)

    def test_wager_updated_by_non_owner(self):
        """A non-owner should not be able to update a wager."""
        self.client.force_authenticate(user=self.user2)
        response = self.client.patch(f"/api/wagers/{self.wager.id}", {"amount": 10})
        self.assertEqual(response.status_code, 403)


class PropPermissionsTestCase(ApiPermissionsTestCase):
    """Tests for permissions related to props."""

    def setUp(self):
        super().setUp()
        # Note that the game is owned by user1, but the prop is owned by user2
        self.game = Game.objects.create(
            name="Test Game", user=self.user1, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="Test prompt", user=self.user2, game=self.game
        )

    def test_prop_updated_by_creator(self):
        """The prop creator should not be able to update an prop."""
        self.client.force_authenticate(user=self.user2)
        response = self.client.patch(f"/api/props/{self.prop.id}", {"result": True})
        self.assertEqual(response.status_code, 403)

    def test_prop_updated_by_game_owner(self):
        """The owner of a game should be able to edit an prop."""
        self.client.force_authenticate(user=self.user1)
        response = self.client.patch(f"/api/props/{self.prop.id}", {"result": True})
        self.assertEqual(response.status_code, 200)

    def test_prop_created_by_unauthorized_creator(self):
        """If a game lists propr creators, randoms should not be able to create."""
        self.game.prop_creators.add(self.user1)
        self.client.force_authenticate(user=self.user2)
        response = self.client.post(
            f"/api/props",
            {
                "config": {"prompt": "Limited prompt"},
                "game": self.game.id,
                "prop_type": "hrd",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 403)

    def test_prop_created_by_authorized_creator(self):
        """If a game lists propr creators, authorized users should be able to create."""
        self.game.prop_creators.add(self.user1)
        self.client.force_authenticate(user=self.user1)
        response = self.client.post(
            f"/api/props",
            {
                "config": {"prompt": "Limited prompt"},
                "game": self.game.id,
                "prop_type": "hrd",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)

    def test_prop_created_without_authorized_creators(self):
        """If a game lists lists no prop creators, anyone can create a prop."""
        self.client.force_authenticate(user=self.user1)
        response = self.client.post(
            f"/api/props",
            {
                "config": {"prompt": "Limited prompt"},
                "game": self.game.id,
                "prop_type": "hrd",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)

