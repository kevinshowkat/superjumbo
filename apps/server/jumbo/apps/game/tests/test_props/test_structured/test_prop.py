from django.test import TestCase
from freezegun import freeze_time

from jumbo.apps.game.props.structured.expressions.core import GreaterThanExpression
from jumbo.apps.game.props.structured.prop import create_expression, create_config


class StructuredPropTestCase(TestCase):
    def test_create_expression(self):
        expr = create_expression({"id": "greater_than", "values": [0, 1]})
        self.assertIsNotNone(expr)
        self.assertFalse(expr.evaluate())

    @freeze_time("2019-11-11")
    def test_complex_expression(self):
        expr = create_expression(
            {
                "id": "greater_than",
                "values": [
                    {"id": "number", "values": ["5"]},
                    {"id": "number", "values": ["3"]},
                ],
            }
        )
        self.assertTrue(expr.evaluate())

    def test_create_config(self):
        """Make sure we can create a configuration from an expression."""
        expr = GreaterThanExpression(0, 1)
        config = create_config(expr)
        self.assertEqual({"id": "greater_than", "values": [0, 1]}, config)
