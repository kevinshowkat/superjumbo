from jumbo.apps.game.props.prop_types import *
from jumbo.apps.game.props.hard_coded_prop import HardCodedProp
from jumbo.apps.game.props.structured.prop import StructuredProp


def get_prop_instance(config, prop_type):
    """Create an prop from an instance and cofiguration."""
    if prop_type == HARD_CODED_OUTCOME:
        return HardCodedProp(config)
    elif prop_type == STRUCTURED_OUTCOME:
        return StructuredProp(config)
    raise ValueError(f"Could not find prop type for {prop_type}")