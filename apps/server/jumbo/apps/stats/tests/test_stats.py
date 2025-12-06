from unittest import skip
from unittest.mock import MagicMock

from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist
from django.utils import timezone
from freezegun import freeze_time

from jumbo.apps.stats.stats import jumbo_stat, evaluate_stat
from jumbo.apps.users.models import Group
from jumbo.apps.game.models import Game, Wager, Prop, GameScore


class StatToolsTestCase(TestCase):
    """Tests for the jumbo_stat decorator and the evaluate_stat function."""

    def setUp(self):
        self.user = User.objects.create_user(username="test_user")
        self.group = Group.objects.create(name="Test Group")
        self.game = Game.objects.create(
            name="Test Game", user=self.user, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="Test Prop", user=self.user, game=self.game
        )
        self.test_stat = MagicMock()

    def test_registers_stat(self):
        """Make sure the jumbo stat decorator registers a stat function."""
        jumbo_stat("test_stat")(self.test_stat)
        evaluate_stat({"name": "test_stat"})
        self.test_stat.assert_called()

    def test_raises_if_missing_kwarg(self):
        """The stat should throw if we expect a user and don't have one."""
        jumbo_stat("test_stat", required=["user"])(self.test_stat)
        self.assertRaises(ValueError, evaluate_stat, {"name": "test_stat"})

    def test_throws_if_cant_find_kwarg(self):
        """If we get a bad user throw."""
        jumbo_stat("test_stat", required=["user"])(self.test_stat)
        self.assertRaises(
            ObjectDoesNotExist, evaluate_stat, {"name": "test_stat", "user": 100}
        )

    def test_extracts_user(self):
        """Make sure that we extract the user from the stat_config."""
        jumbo_stat("test_stat", required=["user"])(self.test_stat)
        evaluate_stat({"name": "test_stat", "user": self.user.id})
        self.test_stat.assert_called_with(user=self.user)

    def test_extracts_group(self):
        """Make sure that we extract the group from the stat_config."""
        jumbo_stat("test_stat", required=["group"])(self.test_stat)
        evaluate_stat({"name": "test_stat", "group": self.group.id})
        self.test_stat.assert_called_with(group=self.group)

    def test_extracts_game(self):
        """Make sure that we extract the game from the stat_config."""
        jumbo_stat("test_stat", required=["game"])(self.test_stat)
        evaluate_stat({"name": "test_stat", "game": self.game.id})
        self.test_stat.assert_called_with(game=self.game)

    def test_extracts_prop(self):
        """Make sure that we extract the prop from the stat_config."""
        jumbo_stat("test_stat", required=["prop"])(self.test_stat)
        evaluate_stat({"name": "test_stat", "prop": self.prop.id})
        self.test_stat.assert_called_with(prop=self.prop)


class StatsTestCase(TestCase):
    """Tests for all of the stats that we actually run."""

    def setUp(self):
        self.user = User.objects.create_user(username="test_user")
        self.user2 = User.objects.create_user(username="test_user2")
        self.group = Group.objects.create(name="Test Group")
        self.user.profile.group = self.group
        self.user.profile.save()
        self.game = Game.objects.create(
            name="Test Game", user=self.user, end_time=timezone.now()
        )
        self.prop = Prop.objects.create_hardcoded(
            prompt="Test Prop", user=self.user, game=self.game
        )

        with freeze_time("2019-12-01"):
            self.wager = Wager.objects.create(
                prop=self.prop,
                user=self.user,
                prediction=True,
                amount=10,
                group=self.group,
            )
            self.wager2 = Wager.objects.create(
                prop=self.prop, user=self.user2, prediction=False, amount=100
            )

    def test_num_games_created(self):
        """We should be able to get the number of games a user created."""
        self.assertEqual(
            evaluate_stat({"name": "num_games_created", "user": self.user.id}), 1
        )

    def test_num_games_played(self):
        """We should be able to get the number of games a user has played."""
        self.assertEqual(
            evaluate_stat({"name": "num_games_played", "user": self.user.id}), 1
        )

    def test_num_props_created(self):
        """We should be able to get the number of props a user has created."""
        self.assertEqual(
            evaluate_stat({"name": "num_props_created", "user": self.user.id}), 1
        )

    def test_num_wagers_on_created_props(self):
        """We should be able to get the number of wagers placed on props you created."""
        self.assertEqual(
            evaluate_stat(
                {"name": "num_wagers_on_created_props", "user": self.user.id}
            ),
            2,
        )

    def test_num_props(self):
        """We should be able to get the number of props in a game."""
        self.assertEqual(evaluate_stat({"name": "num_props", "game": self.game.id}), 1)

    def test_num_groups(self):
        """We should be able to get the number of groups in a game."""
        self.assertEqual(evaluate_stat({"name": "num_groups", "game": self.game.id}), 1)

    def test_num_players(self):
        """We should be able to get the number of players in a game."""
        self.assertEqual(
            evaluate_stat({"name": "num_players", "game": self.game.id}), 2
        )

    def test_num_wagers(self):
        """We should be able to get the total wagers for a game."""
        self.assertEqual(evaluate_stat({"name": "num_wagers", "game": self.game.id}), 2)

    def test_num_wagers_with_group(self):
        """We should be able to get the total wagers for a game and group."""
        self.assertEqual(
            evaluate_stat(
                {"name": "num_wagers", "game": self.game.id, "group": self.group.id}
            ),
            1,
        )

    def test_num_wagers_with_prop(self):
        """We should be able to get the total wagers for a game and prop."""
        self.assertEqual(
            evaluate_stat(
                {"name": "num_wagers", "game": self.game.id, "prop": self.prop.id}
            ),
            2,
        )

    def test_num_wagers_with_user(self):
        """We should be able to get the total wagers for a game and user."""
        self.assertEqual(
            evaluate_stat(
                {"name": "num_wagers", "game": self.game.id, "user": self.user.id}
            ),
            1,
        )

    def test_total_amount_wagered(self):
        """We should be able to get the total amount wagered for a game."""
        self.assertEqual(
            evaluate_stat({"name": "total_amount_wagered", "game": self.game.id}), 110
        )

    def test_total_amount_wagered_with_group(self):
        """We should be able to get the total amount wagered for a game and group."""
        self.assertEqual(
            evaluate_stat(
                {
                    "name": "total_amount_wagered",
                    "game": self.game.id,
                    "group": self.group.id,
                }
            ),
            10,
        )

    def test_total_amount_wagered_with_prop(self):
        """We should be able to get the total amount wagered for a game and prop."""
        self.assertEqual(
            evaluate_stat(
                {
                    "name": "total_amount_wagered",
                    "game": self.game.id,
                    "prop": self.prop.id,
                }
            ),
            110,
        )

    def test_total_amount_wagered_with_user(self):
        """We should be able to get the total amount wagered for a game and a user."""
        self.assertEqual(
            evaluate_stat(
                {
                    "name": "total_amount_wagered",
                    "game": self.game.id,
                    "user": self.user.id,
                }
            ),
            10,
        )

    def test_num_positive_wagers_with_prop(self):
        """We should be able to get the total positive wagers for a game and prop."""
        self.assertEqual(
            evaluate_stat(
                {
                    "name": "num_positive_wagers",
                    "game": self.game.id,
                    "prop": self.prop.id,
                }
            ),
            1,
        )

    def test_total_positive_amount_wagered_with_prop(self):
        """We should be able to get the total positive amount wagered for a game and prop."""
        self.assertEqual(
            evaluate_stat(
                {
                    "name": "total_positive_amount_wagered",
                    "game": self.game.id,
                    "prop": self.prop.id,
                }
            ),
            10,
        )

    def test_game_winer_user(self):
        """We should be able to get the user winner of a completed game."""
        GameScore.objects.create(game=self.game, user=self.user, score=100)
        self.assertEqual(
            evaluate_stat({"name": "game_winner", "game": self.game.id}),
            self.user.username,
        )

    def test_game_winner_group(self):
        """We should be able to get the group winner of a completed game."""
        GameScore.objects.create(game=self.game, group=self.group, score=100)
        self.assertEqual(
            evaluate_stat({"name": "game_winner", "game": self.game.id}),
            self.group.name,
        )

    def test_game_winner_without_scores(self):
        """We should get none if we ask for the winner before scoring."""
        self.assertIsNone(evaluate_stat({"name": "game_winner", "game": self.game.id}))

    @skip("Tie breaker is not implememnted yet.")
    def test_game_winner_tie_breaker(self):
        """If there is a tie we would default to the player/team who has the earliest wager."""
        GameScore.objects.create(game=self.game, group=self.group, score=100)
        GameScore.objects.create(game=self.game, user=self.user2, score=100)

        # Rebuild wagers such that user2 has a wager before the group
        Wager.objects.all().delete()
        with freeze_time("2020-01-02"):
            Wager.objects.create(
                prop=self.prop,
                user=self.user,
                prediction=False,
                amount=10,
                group=self.group,
            )

        with freeze_time("2020-01-01"):
            Wager.objects.create(
                prop=self.prop, user=self.user2, prediction=False, amount=100
            )

        self.assertEqual(
            evaluate_stat({"name": "game_winner", "game": self.game.id}),
            self.user2.username,
        )

    def test_lifetime_wagered(self):
        """lifetime_wagered returns the total amount wagered by the user."""
        self.assertEqual(
            evaluate_stat({"name": "lifetime_wagered", "user": self.user.id}), 10
        )

    def test_last_week_wagered(self):
        """last_week_wagered returns the total amount wagered by the user in the last week (Monday - Monday)."""
        # Sunday (included)
        with freeze_time("2019-12-29"):
            Wager.objects.create(
                prop=self.prop, user=self.user, prediction=False, amount=100
            )
        # Monday at 1:30AM EST (not included)
        with freeze_time("2019-12-30 6:30:01"):
            Wager.objects.create(
                prop=self.prop, user=self.user, prediction=False, amount=44
            )
        # Thursday (not included)
        with freeze_time("2020-01-02"):
            Wager.objects.create(
                prop=self.prop, user=self.user, prediction=False, amount=33
            )
            self.assertEqual(
                evaluate_stat({"name": "last_week_wagered", "user": self.user.id}), 100
            )

    def test_referral_number(self):
        """Referall number returns number of referrals by user in the week"""
        with freeze_time("2019-12-29"):
            self.user2.profile.referred_by = "test_user"
            self.user2.profile.save()

        with freeze_time("2020-01-02"):
            self.assertEqual(
                evaluate_stat({"name": "last_week_referral_number", "user": self.user2.id}), 1
            )
            self.assertEqual(
                evaluate_stat({"name": "last_week_referral_number", "user": self.user.id}), 1
            )
            self.assertEqual(
                evaluate_stat({"name": "this_week_referral_number", "user": self.user.id}), 0
            )

    def test_yesterday_wagered(self):
        """yesterday_wagered returns the total amount wagered by the user on the previous day."""
        with freeze_time("2020-01-01"):
            Wager.objects.create(
                prop=self.prop, user=self.user, prediction=False, amount=100
            )
        with freeze_time("2020-01-02"):
            self.assertEqual(
                evaluate_stat({"name": "yesterday_wagered", "user": self.user.id}), 100
            )

    def test_lifetime_score_total(self):
        """lifetime_score_total returns the total of the users' game scores."""
        GameScore.objects.create(game=self.game, user=self.user, score=77)
        self.assertEqual(
            evaluate_stat({"name": "lifetime_score_total", "user": self.user.id}), 77
        )

    def test_weekly_score_total(self):
        """weekly_score_total returns the total points won by the user in the week (Monday - Monday)."""
        # Sunday (not included)
        with freeze_time("2019-12-29"):
            prev_wk_game = Game.objects.create(
                name="Test Game", user=self.user, end_time=timezone.now()
            )
            GameScore.objects.create(game=prev_wk_game, user=self.user, score=33)

        # Monday at 1:30AM EST (included)
        with freeze_time("2019-12-30 6:30:01"):
            current_wk_game = Game.objects.create(
                name="Test Game", user=self.user, end_time=timezone.now()
            )
            GameScore.objects.create(game=current_wk_game, user=self.user, score=44)
            self.user.profile.referred_by = "test_user2"
            self.user.profile.save()

        # Thursday
        with freeze_time("2020-01-02"):
            today_game = Game.objects.create(
                name="Test Game", user=self.user, end_time=timezone.now()
            )
            GameScore.objects.create(game=today_game, user=self.user, score=21)
            self.assertEqual(
                evaluate_stat({"name": "weekly_score_total", "user": self.user.id}), 565
            )
            self.assertEqual(
                evaluate_stat({"name": "weekly_score_total", "user": self.user2.id}), 500
            )

    def test_lifetime_win_count(self):
        """lifetime_win_count returns the total number of games where the player was the winner."""
        GameScore.objects.create(game=self.game, user=self.user, score=300)
        self.assertEqual(
            evaluate_stat({"name": "lifetime_win_count", "user": self.user.id}), 1
        )

    def test_lifetime_points_won(self):
        """test_lifetime_points_won returns the total amount wagered in every game where the player was the winner and the game had is_cash_prize set to false."""
        # is_cash_prize false game (should count for 347)
        g1 = Game.objects.create(
            name="Test Game",
            user=self.user,
            end_time=timezone.now(),
            is_cash_prize=False,
        )
        prop = Prop.objects.create_hardcoded(
            prompt="Test Prop", user=self.user, game=g1
        )
        Wager.objects.create(prop=prop, user=self.user, prediction=True, amount=123)
        Wager.objects.create(prop=prop, user=self.user2, prediction=True, amount=224)
        GameScore.objects.create(game=g1, user=self.user, score=123)

        # is_cash_prize true game (should not count towards the lifetime points)
        g2 = Game.objects.create(
            name="Test Game",
            user=self.user,
            end_time=timezone.now(),
            is_cash_prize=True,
        )
        p2 = Prop.objects.create_hardcoded(prompt="Test Prop", user=self.user, game=g2)
        Wager.objects.create(prop=p2, user=self.user, prediction=True, amount=444)
        GameScore.objects.create(game=g2, user=self.user, score=444)

        self.assertEqual(
            evaluate_stat({"name": "lifetime_points_won", "user": self.user.id}), 347
        )

    def test_num_wagers_on_user_props(self):
        """Test we can count the number of wagers made on a user's props."""
        self.assertEqual(
            evaluate_stat({"name": "num_wagers_on_user_props", "user": self.user.id}), 2
        )

    def test_total_wagered_on_your_props(self):
        """Test we can count the amount wagered made on a user's props."""
        with freeze_time("2019-12-07"):
            self.assertEqual(
                evaluate_stat(
                    {"name": "last_week_wagered_on_your_props", "user": self.user.id}
                ),
                110,
            )
