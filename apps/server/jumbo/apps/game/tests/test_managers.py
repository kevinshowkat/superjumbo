from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone

from jumbo.apps.game.models import Game, Prop
from jumbo.apps.game.props.prop_types import HARD_CODED_OUTCOME


class PropManagerTestCase(TestCase):
    """Tests for the prop manager."""

    def setUp(self):
        self.user = User.objects.create_user(username="test")
        self.game = Game.objects.create(
            name="Test", user=self.user, end_time=timezone.now()
        )

    def test_create_hardcoded(self):
        """The manager should support creating a hard coded prop."""
        result = Prop.objects.create_hardcoded(
            prompt="Test Prompt", user=self.user, game=self.game
        )
        self.assertEqual(result.prop_type, HARD_CODED_OUTCOME)
        self.assertEqual(result.config, {"prompt": "Test Prompt"})

