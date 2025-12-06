from django.db import models

from jumbo.apps.game.props.prop_types import (
    HARD_CODED_OUTCOME,
    STRUCTURED_OUTCOME,
)
from jumbo.apps.game.props.structured.prop import create_config


class PropManager(models.Manager):
    def create_hardcoded(self, prompt, *args, **kwargs):
        config = {"prompt": prompt}

        return super().create(
            config=config, prop_type=HARD_CODED_OUTCOME, *args, **kwargs
        )

    def create_structured(self, expression, *args, **kwargs):
        """Create a structured prop from an expression."""
        config = create_config(expression)
        return super().create(
            config=config, prop_type=STRUCTURED_OUTCOME, *args, **kwargs
        )
