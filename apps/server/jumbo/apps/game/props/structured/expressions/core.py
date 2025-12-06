"""
This file contains structured prop components that are core to all props.

This includes things like comparisions (>, <, =) as well as simple operators
like sum, constant expressions, etc.
"""

from .expression import Expression


def evaluate_if_necessary(expression):
    if hasattr(expression, "evaluate"):
        return expression.evaluate()
    return expression


class NumberExpression(Expression):
    """Allows someone to enter a raw number as part of an expression."""

    INPUT = ["float"]
    OUTPUT = "float"
    ID = "number"
    DISPLAY = "Number"

    def __init__(self, value):
        super().__init__(value)
        self.value = value

    def evaluate(self):
        return float(self.value)

    def get_prompt(self):
        return str(self.value)


class GreaterThanExpression(Expression):

    INPUT = ["float", "float"]
    OUTPUT = "bool"
    ID = "greater_than"
    DISPLAY = "Greater Than"

    def __init__(self, value1, value2):
        super().__init__(value1, value2)

    def evaluate(self):
        return evaluate_if_necessary(self.values[0]) > evaluate_if_necessary(
            self.values[1]
        )

    def get_prompt(self):
        return f"Will {self.values[0].get_prompt()} be greater than {self.values[1].get_prompt()} tonight?"


AVAILABLE_EXPRESSIONS = [GreaterThanExpression, NumberExpression]
