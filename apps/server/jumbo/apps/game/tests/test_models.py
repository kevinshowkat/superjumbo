from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from unittest import skip

from jumbo.apps.users.models import Group
from jumbo.apps.game.models import Prop, Game, Wager, GameScore


class PropTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="test")
        self.game = Game.objects.create(
            name="Test Game", user=self.user, end_time=timezone.now()
        )

    def test_prompt(self):
        """Get the prompt from the prop object."""
        prop = Prop.objects.create_hardcoded(
            user=self.user, game=self.game, prompt="Test Prompt"
        )
        self.assertEqual(prop.get_prompt(), "Test Prompt")

@skip("TODO: These shouldnt depend on redis being set up on stage")
class GameTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="test")
        self.game = Game.objects.create(
            name="Test Game", user=self.user, end_time=timezone.now()
        )
        self.group = Group.objects.create(name="Test")
        self.user.profile.group = self.group
        self.user.profile.save()

    def test_score(self):
        """It should score a game with evaluated props."""
        prop = Prop.objects.create_hardcoded(
            prompt="This has been evaluated",
            user=self.user,
            game=self.game,
            result=True,
        )
        # Make at least one wager
        Wager.objects.create(
            prop=prop,
            user=self.user,
            group=self.user.profile.group,
            prediction=True,
            amount=50,
        )
        self.game.score()
        score = GameScore.objects.get(group=self.group, game=self.game)
        self.assertEqual(score.score, 50)

    def test_score_with_bad_props(self):
        """A game should fail to score if one of the props can't be evaluated."""
        Prop.objects.create_hardcoded(
            prompt="This won't get evaluated", user=self.user, game=self.game
        )
        self.assertRaises(Exception, self.game.score)

    def test_score_with_individual(self):
        """A game should be able to score even if the user isn't part of a group."""
        self.user.profile.group = None
        self.user.profile.save()
        prop = Prop.objects.create_hardcoded(
            prompt="This has been evaluated",
            user=self.user,
            game=self.game,
            result=True,
        )
        # Make at least one wager
        Wager.objects.create(
            prop=prop,
            user=self.user,
            group=self.user.profile.group,
            prediction=True,
            amount=50,
        )

        self.game.score()
        score = GameScore.objects.get(user=self.user, game=self.game)
        self.assertEqual(score.score, 50)

