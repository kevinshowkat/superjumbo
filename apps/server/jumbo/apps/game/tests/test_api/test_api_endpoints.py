"""
Tests for custom endpoints in the API
"""

from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APIClient

from jumbo.apps.game.models import Game, Prop, GameScore


class ApiEndpointsTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="test")
        self.user_2 = User.objects.create_user(username="test_2")
        self.user_3 = User.objects.create_user(username="test_3")
        self.user_4 = User.objects.create_user(username="test_4")
        self.game = Game.objects.create(
            name="Test Game", user=self.user, code="ABC", end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="test", user=self.user, game=self.game
        )

    def test_check_game_code_valid(self):
        """Make sure we can check the game code against a game."""
        response = self.client.post(
            f"/api/games/{self.game.id}/check_code", {"code": "ABC"}
        )
        self.assertEqual(response.status_code, 204)

    def test_check_game_code_invalid(self):
        """Make sure we reject if the code is invalid"""
        response = self.client.post(
            f"/api/games/{self.game.id}/check_code", {"code": "foo"}
        )
        self.assertEqual(response.status_code, 400)

    def test_max_wager_without_auth(self):
        """If we try to get the max wager without authenticating we should get 0."""
        response = self.client.get(f"/api/props/{self.prop.id}/max_wager")
        self.assertEqual(response.json()["max_amount"], 0)

    def test_max_wager(self):
        """If we try to get the max wager with authenticating we should get 100."""
        self.client.force_authenticate(self.user)
        response = self.client.get(f"/api/props/{self.prop.id}/max_wager")
        self.assertEqual(response.json()["max_amount"], 100)

    def test_leaderboard(self):
        """Make sure leaderboard endpoint works as expected."""
        GameScore.objects.create(game=self.game, user=self.user, score=0)
        response = self.client.get(f"/api/game_scores/leaderboard")
        self.assertEqual(response.status_code, 200)

    def test_leaderboard_with_referral(self):
        """Make sure leaderboard endpoint works as expected with referrals."""
        self.user_2.profile.referred_by = "test"
        self.user_2.profile.save()
        self.user_3.profile.referred_by = "test"
        self.user_3.profile.save()
        self.user_4.profile.referred_by = "test"
        self.user_4.profile.save()
        GameScore.objects.create(game=self.game, user=self.user, score=0)
        GameScore.objects.create(game=self.game, user=self.user_2, score=0)
        response = self.client.get(f"/api/game_scores/leaderboard")
        self.assertEqual(response.status_code, 200)

    def test_multipliers(self):
        """Make sure multipliers endpoint works as expected."""
        response = self.client.get(f"/api/props/multipliers")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(1, len(response.data["multipliers"]))
