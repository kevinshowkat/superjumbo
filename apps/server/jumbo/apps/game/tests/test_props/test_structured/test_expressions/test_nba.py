from django.test import TestCase

from jumbo.apps.game.props.structured.expressions.nba import (
    NbaPlayerExpression,
    NbaTeamExpression,
    NbaPlayerStat,
    NbaTeamStat,
)


class NBATestCase(TestCase):
    def test_all_player_stats(self):
        """
        Make sure all of the possible NBA stats parse properly.
        
        WARNING: This Test actually hits the API and so can be quite slow.
        """
        for stat in NbaPlayerStat.OPTIONS:
            expr = NbaPlayerExpression("265", stat["id"])
            self.assertIsNotNone(expr.evaluate())
            self.assertIsNotNone(expr.get_prompt())

