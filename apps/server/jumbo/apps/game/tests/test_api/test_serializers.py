"""
Tests serializers in the API
"""

from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APIClient

from jumbo.apps.game.models import Game, Prop


class ApiSerializersTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="test")
        self.game = Game.objects.create(
            name="Test Game", user=self.user, code="ABC", end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="test", user=self.user, game=self.game
        )

    def test_prop_contais_multiplier(self):
        response = self.client.get(f"/api/props/{self.prop.id}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["multiplier"], 1)
