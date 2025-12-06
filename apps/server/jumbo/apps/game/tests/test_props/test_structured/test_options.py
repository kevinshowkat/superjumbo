from unittest import skip

from django.test import TestCase

from jumbo.apps.game.props.structured.options import get_structured_prop_options


class StructuredPropOptionsTestCase(TestCase):
    """Make sure we can get the proper options from structured props."""

    @skip("Add nba expressions in all_expressions.py")
    def test_contains_types(self):
        """Make sure that the options includes possible types."""
        options = get_structured_prop_options()
        self.assertIn("types", options)
        self.assertIn("nba_team", options["types"])
        nba_team_type = options["types"]["nba_team"]
        self.assertEqual("🏀 Select a team", nba_team_type["display"])

    @skip("Add nba expressions in all_expressions.py")
    def test_contains_expressions(self):
        """Make sure that the options include possible expressions."""
        options = get_structured_prop_options()
        self.assertIn("expressions", options)
        self.assertIn("nba_player_expression", options["expressions"])
        nba_player_expression = options["expressions"]["nba_player_expression"]
        self.assertEqual(
            {
                "display": "NBA Player",
                "input": ["nba_player", "nba_player_stat"],
                "output": "float",
            },
            nba_player_expression,
        )
