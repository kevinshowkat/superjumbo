from typing import Union

from jumbo.apps.game.props.prop import Prop

from .expressions.all_expressions import AVAILABLE_EXPRESSIONS
from .expressions.expression import Expression


class StructuredProp(Prop):
    """Structured prop that can be automatically evaluated."""

    def __init__(self, config):
        self.expression = create_expression(config)

    def get_prompt(self) -> str:
        return self.expression.get_prompt()

    def evaluate(self) -> Union[str, None]:
        return self.expression.evaluate()

    def get_evaluation_details(self):
        return ""


def create_expression(config):
    if type(config) != dict:
        return config
    expr_classes = [x for x in AVAILABLE_EXPRESSIONS if x.ID == config["id"]]
    if len(expr_classes) != 1:
        raise ValueError("Could not parse expression.")
    inputs = [create_expression(x) for x in config["values"]]
    expr = expr_classes[0](*inputs)
    return expr


def create_config(expression):
    """Creates a config that represents an expression."""
    if not isinstance(expression, Expression):
        return expression
    return {
        "id": expression.ID,
        "values": [create_config(x) for x in expression.values],
    }

