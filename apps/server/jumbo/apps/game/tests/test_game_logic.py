from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone

from jumbo.apps.game.game_logic import (
    get_max_prop_wager_amount,
    get_multiplier,
    get_consensus,
    get_final_wager_amount,
    get_game_score,
)
from jumbo.apps.game.models import Game, Prop, Wager
from jumbo.apps.users.models import Group


class MaxWagerAmountTestCase(TestCase):
    """Tests for calculating the maximum wager."""

    def setUp(self):
        self.user = User.objects.create_user(username="test_user")
        self.user2 = User.objects.create_user(username="test_user2")
        self.group = Group.objects.create(name="test")
        self.game = Game.objects.create(
            name="test", user=self.user, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="test", user=self.user, game=self.game
        )
        self.prop2 = Prop.objects.create_hardcoded(
            prompt="test2", user=self.user, game=self.game
        )

    def test_wis_enforces_single_user_limit(self):
        """For a WIS game, a single user should be limited to 100 points."""
        self.assertEqual(get_max_prop_wager_amount(self.prop, self.user), 100)

    def test_wis_deducts_other_wagers(self):
        """For a WIS game, other wagers should be deducted from the maximum."""
        Wager.objects.create(
            user=self.user, amount=25, prop=self.prop2, prediction=True
        )
        self.assertEqual(get_max_prop_wager_amount(self.prop, self.user), 75)

    def test_increases_maximum_with_group(self):
        """For any type of game, the maximum amount that can be wagered should increase with group size."""
        self.assertEqual(get_max_prop_wager_amount(self.prop, self.user), 100)
        self.user.profile.group = self.group
        self.user.profile.save()
        self.assertEqual(get_max_prop_wager_amount(self.prop, self.user), 100)
        self.user2.profile.group = self.group
        self.user2.profile.save()
        self.assertEqual(get_max_prop_wager_amount(self.prop, self.user), 158)

    def test_supports_wager_exclusion(self):
        """We should be able to exclude a wager from the calculations (because we're updating that wager)."""
        wager = Wager.objects.create(
            user=self.user, amount=25, prop=self.prop, prediction=True
        )
        self.assertEqual(get_max_prop_wager_amount(self.prop, self.user), 100)

    def test_uses_fixed_pot_for_coop(self):
        """A coop game wager amount does not depend on other wagers already made."""
        self.game.game_type = Game.COOPERATIVE_PLAY
        self.game.save()
        Wager.objects.create(
            user=self.user, amount=25, prop=self.prop2, prediction=True
        )
        self.assertEqual(get_max_prop_wager_amount(self.prop, self.user), 100)


class PropMultiplierTestCase(TestCase):
    """Tests for calculating the prop multipliers."""

    def setUp(self):
        self.user = User.objects.create_user(username="test_user")
        self.user2 = User.objects.create_user(username="test_user2")
        self.game = Game.objects.create(
            name="test", user=self.user, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="test", user=self.user, game=self.game
        )

    def test_default_multiplier(self):
        """Without any wagers a prop should have a multiplier of x1."""
        self.assertEqual(get_multiplier(self.prop), 1)

    def test_with_no_controversy(self):
        """If there is no disagreement a prop should have a low multiplier."""
        for i in range(0, 2):
            user = User.objects.create_user(username=f"test{i}")
            Wager.objects.create(user=user, prop=self.prop, prediction=True, amount=5)

        self.assertEqual(get_multiplier(self.prop), 0.25)

    def test_with_controversy(self):
        """If there is disagreement a prop should have a high multiplier."""
        for i in range(0, 5):
            user = User.objects.create_user(username=f"test{i}")
            Wager.objects.create(user=user, prop=self.prop, prediction=True, amount=5)

        for i in range(5, 11):
            user = User.objects.create_user(username=f"test{i}")
            Wager.objects.create(user=user, prop=self.prop, prediction=False, amount=5)

        self.assertTrue(get_multiplier(self.prop) > 3)


class GetConsensusTestCase(TestCase):
    """Tests for whether or not a group reached consensus."""

    def setUp(self):
        self.user = User.objects.create_user(username="test_user")
        self.user2 = User.objects.create_user(username="test_user2")
        self.user3 = User.objects.create_user(username="test_user3")
        self.game = Game.objects.create(
            name="test", user=self.user, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="test", user=self.user, game=self.game
        )
        self.group = Group.objects.create(name="test")
        self.user.profile.group = self.group
        self.user2.profile.group = self.group
        self.user3.profile.group = self.group
        self.user.profile.save()
        self.user2.profile.save()
        self.user3.profile.save()

    def submit_wagers(self, wager1, wager2, wager3):
        """Submit three wagers."""
        if wager1 is not None:
            Wager.objects.create(
                user=self.user,
                prediction=wager1,
                group=self.group,
                amount=0,
                prop=self.prop,
            )

        if wager2 is not None:
            Wager.objects.create(
                user=self.user2,
                prediction=wager2,
                group=self.group,
                amount=0,
                prop=self.prop,
            )

        if wager3 is not None:
            Wager.objects.create(
                user=self.user3,
                prediction=wager3,
                group=self.group,
                amount=0,
                prop=self.prop,
            )

    def test_no_wagers(self):
        """When there are no wagers there is no consensus."""
        self.assertIsNone(get_consensus([]))

    def test_reached_consensus(self):
        """Make sure we can track when they reach consensus."""
        self.submit_wagers(True, True, True)
        self.assertTrue(get_consensus(Wager.objects.filter(group=self.group)))

    def test_fail_consensus(self):
        """Make sure we can track when they fail to reach consensus."""
        self.submit_wagers(True, False, None)
        self.assertIsNone(get_consensus(Wager.objects.filter(group=self.group)))

    def test_counts_absent(self):
        """Make sure that if we pass in the group size, it counts the absent wagers."""
        self.submit_wagers(True, None, None)
        self.assertIsNone(get_consensus(Wager.objects.filter(group=self.group), 3))


class FinalWagerAmountTestCase(TestCase):
    """Tests around calculating the final wager."""

    def setUp(self):
        self.user = User.objects.create_user(username="test_user")
        self.user2 = User.objects.create_user(username="test_user2")
        self.user3 = User.objects.create_user(username="test_user3")
        self.game = Game.objects.create(
            name="test", user=self.user, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="test", user=self.user, game=self.game
        )
        self.group = Group.objects.create(name="test")
        self.user.profile.group = self.group
        self.user2.profile.group = self.group
        self.user3.profile.group = self.group
        self.user.profile.save()
        self.user2.profile.save()
        self.user3.profile.save()
        # Submit three wagers
        self.wager1 = Wager.objects.create(
            user=self.user, prediction=True, group=self.group, amount=25, prop=self.prop
        )
        self.wager2 = Wager.objects.create(
            user=self.user2,
            prediction=True,
            group=self.group,
            amount=50,
            prop=self.prop,
        )
        self.wager3 = Wager.objects.create(
            user=self.user3,
            prediction=True,
            group=self.group,
            amount=50,
            prop=self.prop,
        )

    def test_empty_wagers(self):
        """If there are no wagers the final amount should be 0."""
        self.assertEqual(get_final_wager_amount([], self.group), 0)

    def test_average_group_score(self):
        """We should be able to get the average score for the group."""
        self.assertEqual(
            get_final_wager_amount(
                wagers=Wager.objects.filter(group=self.group), group=self.group
            ),
            41,
        )

    def test_median_group_score(self):
        """We should be able to get the median according to group policy."""
        self.group.scoring = Group.SCORING_MEDIAN
        self.group.save()
        self.assertEqual(
            get_final_wager_amount(
                wagers=Wager.objects.filter(group=self.group), group=self.group
            ),
            50,
        )


class GetGameScoreTestCase(TestCase):
    """Tests for computing the final game score."""

    def setUp(self):
        self.user = User.objects.create_user(username="test_user")
        self.user2 = User.objects.create_user(username="test_user2")
        self.user3 = User.objects.create_user(username="nogroup")
        self.game = Game.objects.create(
            name="test", user=self.user, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="test", user=self.user, game=self.game
        )
        self.group = Group.objects.create(name="test")
        self.user.profile.group = self.group
        self.user2.profile.group = self.group
        self.user.profile.save()
        self.user2.profile.save()
        # Submit three wagers
        self.wager1 = Wager.objects.create(
            user=self.user, prediction=True, group=self.group, amount=50, prop=self.prop
        )
        self.wager2 = Wager.objects.create(
            user=self.user2,
            prediction=True,
            group=self.group,
            amount=50,
            prop=self.prop,
        )

    def test_wis_correct(self):
        """Check the scoring for WIS game where the predictions are correct."""
        self.prop.result = True
        self.prop.save()
        # The final score will be 50, since the group correctly
        # predicted the only prop, all bet 50 points, and the multiplier is x1.
        self.assertEqual(get_game_score(self.game, group=self.group)[0], 12.5)

    def test_wis_incorrect(self):
        """Check the scoring for WIS game where the predictions are not correct."""
        self.prop.result = False
        self.prop.save()
        # They failed to get the prop rights, deducting the 50 points on a multiper of x1.
        self.assertEqual(get_game_score(self.game, group=self.group)[0], -12.5)

    def test_coop_incorrect(self):
        """Check the scoring for COOP game where the predictions are not correct."""
        self.prop.result = False
        self.prop.save()
        self.game.game_type = Game.COOPERATIVE_PLAY
        self.game.save()
        # They failed to get any points.
        self.assertEqual(get_game_score(self.game, group=self.group)[0], -12.5)

    def test_no_group(self):
        """The scoring algorithm should work with a single individual."""
        Wager.objects.create(
            user=self.user3, prediction=True, amount=50, prop=self.prop
        )
        self.prop.result = True
        self.prop.save()
        self.assertEqual(get_game_score(self.game, user=self.user3)[0], 12.5)

    def test_includes_details(self):
        """We should get back details as well as the final score."""
        self.prop.result = True
        self.prop.save()
        score, details = get_game_score(self.game, group=self.group)
        self.assertEqual(
            details, [{"prop": self.prop.id, "consensus": True, "bet": 50, "score": 12.5}]
        )
