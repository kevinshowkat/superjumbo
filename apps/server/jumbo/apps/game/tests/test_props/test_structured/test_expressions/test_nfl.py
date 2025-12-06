from django.test import TestCase
from freezegun import freeze_time
from unittest import skip

from jumbo.apps.game.props.structured.expressions.nfl import (
    NflPlayerExpression,
    NflPlayer,
    NflTeam,
    NflTeamExpression,
    NflPlayerStat,
    NflTeamStat,
)

@skip("NFL api is broken for now")
@freeze_time("2019-11-11")
class NFLTestCase(TestCase):
    def test_nfl_player_expression(self):
        """Make sure that the NFL player expression can get the appropriate player stats."""
        expr = NflPlayerExpression("00-0034577", "tds")
        player_stats = expr.get_player_stats()
        self.assertIsNotNone(player_stats)

    def test_nfl_player_tds(self):
        """Make sure we can get the number of TDs for a player."""
        expr = NflPlayerExpression("00-0034577", "tds")
        self.assertEqual(expr.evaluate(), 1)

    def test_nfl_team_expression(self):
        """Make sure that the NFL team expression gets the correct stats."""
        expr = NflTeamExpression("GB", "score")
        team_stats = expr.get_team_stats()
        self.assertIsNotNone(team_stats)

    def test_nfl_team_score_expression(self):
        """Make sure we can check the team score."""
        expr = NflTeamExpression("GB", "score")
        self.assertEqual(expr.evaluate(), 24)

    def test_nfl_team_tds_expression(self):
        expr = NflTeamExpression("GB", "tds")
        self.assertEqual(expr.evaluate(), 3)

    def test_all_player_stats(self):
        """Make sure all of the possible stats parse properly."""
        for stat in NflPlayerStat.OPTIONS:
            expr = NflPlayerExpression("00-0034577", stat["id"])
            self.assertIsNotNone(expr.evaluate())
            self.assertIsNotNone(expr.get_prompt())

    def test_all_team_stats(self):
        """Make sure all of the possible stats parse properly."""
        for stat in NflTeamStat.OPTIONS:
            expr = NflTeamExpression("GB", stat["id"])
            self.assertIsNotNone(expr.evaluate())
            self.assertIsNotNone(expr.get_prompt())

    def test_players_unique(self):
        """The list of players should not contain duplicates."""
        names = [x["display"] for x in NflPlayer.OPTIONS]
        self.assertEqual(len(set(names)), len(names))
