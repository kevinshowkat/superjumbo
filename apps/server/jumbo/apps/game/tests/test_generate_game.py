from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from freezegun import freeze_time

from jumbo.apps.game.generate_game import generate_nba_prop
from jumbo.apps.game.models import Game


@freeze_time("2019-11-11")
class GeneratePropTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("test")
        self.game = Game.objects.create(
            name="test", user=self.user, end_time=timezone.now()
        )

    def test_generates_a_valid_prop(self):
        prop = generate_nba_prop(self.game, self.user)
        self.assertIsNotNone(prop)
        self.assertIsNotNone(prop.get_prompt())
