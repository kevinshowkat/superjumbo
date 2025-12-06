from .expressions.all_expressions import AVAILABLE_EXPRESSIONS, TYPES


def get_structured_prop_options():
    """Creates an options object to help creating new structured props."""
    types = {}
    for t in TYPES:
        if hasattr(t, "FILTERED_OPTIONS"):
            options = t.FILTERED_OPTIONS()
        else:
            options = t.OPTIONS
        types[t.ID] = {"display": t.DISPLAY, "options": options}
    expressions = {
        e.ID: {"display": e.DISPLAY, "input": e.INPUT, "output": e.OUTPUT}
        for e in AVAILABLE_EXPRESSIONS
    }
    return {"types": types, "expressions": expressions}
