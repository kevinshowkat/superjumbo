import os
from split_settings.tools import include

ENVIRONMENT_SETTINGS = "jumbo_settings/development.py"

if os.environ.get("ON_HEROKU", False):
    ENVIRONMENT_SETTINGS = "jumbo_settings/heroku.py"


include("jumbo_settings/base.py", ENVIRONMENT_SETTINGS)

