from typing import List, Union


class Prop:
    def get_prompt(self) -> str:
        pass

    def evaluate(self) -> Union[str, None]:
        pass

    def get_evaluation_details(self) -> str:
        pass
