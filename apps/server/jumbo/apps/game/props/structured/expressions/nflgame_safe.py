"""
A safe version of nflgame.

The NFLGame module has a nasty problem of throwing exceptions
during initialization. This module wraps the underlying nflgame
with exception handling and sensible defaults.
"""


def games(*args, **kwargs):
    return []


teams = []
players = {}

try:
    import nflgame

    games = nflgame.games
    teams = nflgame.teams
    players = nflgame.players
except:
    pass
