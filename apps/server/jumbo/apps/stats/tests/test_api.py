"""Tests for the stats API endpoint."""
from unittest import skip
from django.contrib.auth.models import User
from django.utils import timezone
from jumbo.apps.game.models import Game, User, Prop, Wager
from django.test import TestCase
from rest_framework.test import APIClient


class StatsApiTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="test")
        self.game = Game.objects.create(
            name="test game", user=self.user, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            "test prop", game=self.game, user=self.user
        )

    def test_get_stat(self):
        """Make sure we can fetch a single stat."""
        response = self.client.post(
            "/api/stats",
            {"stats": [{"name": "num_games_created", "user": self.user.id}]},
            format="json",
        )
        self.assertEqual(response.status_code, 200)
        stats = response.json()["stats"]
        self.assertEqual(len(stats), 1)
        self.assertEqual(stats[0], {"name": "num_games_created", "user": 1, "value": 1})

    def test_get_multiple_stats(self):
        """We should be able to get multiple stats at one time."""
        response = self.client.post(
            "/api/stats",
            {
                "stats": [
                    {"name": "num_games_created", "user": self.user.id},
                    {"name": "num_props_created", "user": self.user.id},
                ]
            },
            format="json",
        )
        self.assertEqual(response.status_code, 200)
        stats = response.json()["stats"]
        self.assertEqual(len(stats), 2)
        self.assertEqual(stats[0], {"name": "num_games_created", "user": 1, "value": 1})
        self.assertEqual(stats[1], {"name": "num_props_created", "user": 1, "value": 1})

    def test_handles_error(self):
        """When a stat errors it should include that error."""
        # This request needs a "user" that is missing
        response = self.client.post(
            "/api/stats", {"stats": [{"name": "num_games_created"}]}, format="json"
        )
        self.assertEqual(response.status_code, 200)
        stats = response.json()["stats"]
        self.assertEqual(len(stats), 1)
        self.assertEqual(
            stats[0],
            {"name": "num_games_created", "error": "Missing required argument 'user'"},
        )
