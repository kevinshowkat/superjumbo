from typing import List, Union

from jumbo.apps.game.props.prop import Prop


class HardCodedProp(Prop):
    """
    Simple prop for hardcoded props.
    The configuration must specify both a prompt (string) that can be answered with a boolean.
    """

    def __init__(self, config):
        self.prompt = config["prompt"]

    def get_prompt(self) -> str:
        return self.prompt

    def evaluate(self) -> Union[str, None]:
        # A hard coded prop never has an evaluation; we rely on the model to be updated by hand.
        return None

    def get_evaluation_details(self):
        return ""
