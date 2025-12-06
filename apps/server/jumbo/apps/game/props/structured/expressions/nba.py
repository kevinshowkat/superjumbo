"""
This file contains all of the Structured prop components for the NBA.
"""
import datetime
import dateutil.parser
import requests
import pytz

from django.utils import timezone

from .expression import Expression
from .nba_data import PLAYERS, TEAMS


NBA_REQUEST_CACHE = {}
CACHE_TTL = 3600


def cached_nba_request(endpoint, skip_cache=False):
    """Issues a request to the NBA backend with appropriate caching."""
    if endpoint in NBA_REQUEST_CACHE and not skip_cache:
        if (
            datetime.datetime.now() - NBA_REQUEST_CACHE[endpoint][0]
        ).seconds < CACHE_TTL:
            return NBA_REQUEST_CACHE[endpoint][1]

    headers = {
        "x-rapidapi-host": "api-nba-v1.p.rapidapi.com",
        "x-rapidapi-key": "f63d1feb3dmsh8672211ee868b4fp138ccdjsna88c083e0598",
    }
    response = requests.get(
        f"https://api-nba-v1.p.rapidapi.com/{endpoint}", headers=headers
    )

    if response.status_code == 200:
        data = response.json()["api"]
        NBA_REQUEST_CACHE[endpoint] = (datetime.datetime.now(), data)
        return data
    else:
        raise RuntimeError(
            f"Unexpected response code for {endpoint} {response.status_code}"
        )


def get_games_for_date(when):
    """Gets all of the games for a given date."""
    games = cached_nba_request(f"games/league/standard/2019")["games"]
    return [
        x
        for x in games
        if dateutil.parser.parse(x["startTimeUTC"])
        .astimezone(pytz.timezone("US/Eastern"))
        .date()
        == when
    ]


def get_nba_game(team_id):
    """Gets the most recent game that a team has competed in."""
    team_games = sorted(
        cached_nba_request(f"games/league/standard/2019")["games"],
        key=lambda x: x["startTimeUTC"],
    )
    most_recent = None
    for game in team_games:
        if game["hTeam"]["teamId"] != team_id and game["vTeam"]["teamId"] != team_id:
            continue
        if game["statusGame"] == "Finished":
            most_recent = game

    if most_recent is None:
        raise RuntimeError(f"Could not find a game for team {team_id}")
    return most_recent


def get_detailed_player_stats_for_game(game):
    """Gets detailed stats about a given player in a game."""
    return cached_nba_request(f"statistics/players/gameId/{game['gameId']}")


def get_detailed_game_stats(game):
    """Gets detailed stats about a given game."""
    return cached_nba_request(f"statistics/games/gameId/{game['gameId']}")


def get_nba_teams_playing_today():
    """Returns the list of teams that are playing today."""
    current_date = timezone.now().astimezone(pytz.timezone("US/Eastern")).date()
    games = get_games_for_date(current_date)
    if len(games) == 0:
        return []

    teams = list(
        set(x["vTeam"]["teamId"] for x in games).union(
            set(x["hTeam"]["teamId"] for x in games)
        )
    )

    return [
        {"id": team_id, "display": TEAMS[team_id]}
        for team_id in teams
        if team_id in TEAMS
    ]


def get_nba_versus_today():
    """Returns a list of teams that are playing today as "home" and "away" pairs."""
    current_date = timezone.now().astimezone(pytz.timezone("US/Eastern")).date()
    games = get_games_for_date(current_date)
    if len(games) == 0:
        return []

    return [(x["hTeam"]["teamId"], x["vTeam"]["teamId"]) for x in games]


def get_nba_players_playing_today():
    """Returns a list of players that are playing today, as NbaPlayer.OPTIONS."""
    teams = set([x["id"] for x in get_nba_teams_playing_today()])
    return [
        {"id": player_id, "display": PLAYERS[player_id]["full_name"]}
        for player_id in PLAYERS
        if PLAYERS[player_id]["team_id"] in teams
    ]


class NbaTeam:
    """This is a type that represents a single NBA team."""

    ID = "nba_team"
    DISPLAY = "🏀 Choose a team playing tonight"
    OPTIONS = [
        {"id": team_id, "display": display} for team_id, display in TEAMS.items()
    ]
    FILTERED_OPTIONS = get_nba_teams_playing_today


class NbaTeamStat:
    """Stats that apply to teams."""

    ID = "nba_team_stat"
    DISPLAY = "📊 Choose a stat"
    OPTIONS = [
        {"id": "score", "display": "Points Scored 💯"},
        {"id": "rebounds", "display": "Rebounds 🤗"},
        {"id": "tp", "display": "3 Pointers Made 3⃣"},
        {"id": "tpa", "display": "3 Pointers Attempted 3⃣"},
        {"id": "tpm", "display": "3 Pointers Missed 🧱"},
#       {"id": "ft", "display": "Free Throws Made"},
#       {"id": "fta", "display": "Free Throws Attempted"},
#       {"id": "ftm", "display": "🧱 Free Throws Missed"},
        {"id": "turnovers", "display": "Turnovers 💩"},
        {"id": "steals", "display": "Steals 🥋"},
        {"id": "blocks", "display": "Blocks 🚫"},
        {"id": "assists", "display": "Assists 🙏"},
    ]


class NbaPlayer:
    """This is a type that represents an NBA player."""

    ID = "nba_player"
    DISPLAY = "⛹️ Search for a player playing tonight"
    OPTIONS = [
        {"id": player_id, "display": player["full_name"]}
        for player_id, player in PLAYERS.items()
    ]
    FILTERED_OPTIONS = get_nba_players_playing_today


class NbaPlayerStat:
    """Stats that apply to players."""

    ID = "nba_player_stat"
    DISPLAY = "📊 Choose a stat"
    OPTIONS = [
        {"id": "score", "display": "Points Scored 💯"},
        {"id": "rebounds", "display": "Rebounds 🤗"},
#        {"id": "fg", "display": "Field Goals Made"},
#        {"id": "fga", "display": "Field Goals Attempted"},
#        {"id": "fgm", "display": "Field Goals Missed"},
        {"id": "tp", "display": "3 Pointers Made 3⃣"},
        {"id": "tpa", "display": "3 Pointers Attempted 3⃣"},
        {"id": "tpm", "display": "3 Pointers Missed 🧱"},
#        {"id": "ft", "display": "Free Throws Made"},
        #{"id": "fta", "display": "Free Throws Attempted"},
        #{"id": "ftm", "display": "Free throws Missed"},
        {"id": "turnovers", "display": "Turnovers 💩"},
        {"id": "steals", "display": "Steals 🥋"},
        {"id": "blocks", "display": "Blocks 🚫"},
        {"id": "assists", "display": "Assists 🙏"},
    ]


class NbaTeamExpression(Expression):
    """An expression that accepts an NBA team."""

    ID = "nba_team_expression"
    DISPLAY = "NBA Team"
    INPUT = [NbaTeam.ID, NbaTeamStat.ID]
    OUTPUT = "float"

    def __init__(self, team_id: str, stat: str):
        super().__init__(team_id, stat)
        self.team_id = team_id
        self.stat = stat

    def evaluate(self):
        game = get_nba_game(self.team_id)
        game_stats = get_detailed_game_stats(game)
        team_stats = None
        for stat in game_stats["statistics"]:
            if stat["teamId"] == self.team_id:
                team_stats = stat
                break
        if team_stats is None:
            return 0

        value = 0
        if self.stat == "score":
            value = team_stats["points"]
        elif self.stat == "rebounds":
            value = team_stats["totReb"]
        elif self.stat == "tp":
            value = team_stats["tpm"]
        elif self.stat == "tpa":
            value = team_stats["tpa"]
        elif self.stat == "tpm":
            value = safe_to_int(team_stats["tpa"]) - safe_to_int(team_stats["tpm"])
        elif self.stat == "ft":
            value = team_stats["ftm"]
        elif self.stat == "fta":
            value = team_stats["fta"]
        elif self.stat == "ftm":
            value = safe_to_int(team_stats["fta"]) - safe_to_int(team_stats["ftm"])
        elif self.stat == "turnovers":
            value = team_stats["turnovers"]
        elif self.stat == "steals":
            value = team_stats["steals"]
        elif self.stat == "blocks":
            value = team_stats["blocks"]
        elif self.stat == "assists":
            value = team_stats["assists"]
        else:
            raise ValueError(f"Unknown Stat {self.stat}")
        return safe_to_int(value)

    def get_prompt(self):
        team_name = TEAMS[self.team_id]
        if self.stat == "score":
            return f"the {team_name}'s final score"
        elif self.stat == "rebounds":
            return f"the {team_name}'s rebounds"
        elif self.stat == "tp":
            return f"the {team_name}'s 3 pointers made"
        elif self.stat == "tpa":
            return f"the {team_name}'s 3 pointers attempted"
        elif self.stat == "tpm":
            return f"the {team_name}'s 3 pointers missed"
        elif self.stat == "ft":
            return f"the {team_name}'s free throws made"
        elif self.stat == "fta":
            return f"the {team_name}'s free throws attempted"
        elif self.stat == "ftm":
            return f"the {team_name}'s free throws missed"
        elif self.stat == "turnovers":
            return f"the {team_name}'s turnovers"
        elif self.stat == "steals":
            return f"the {team_name}'s steals"
        elif self.stat == "blocks":
            return f"the {team_name}'s blocks"
        elif self.stat == "assists":
            return f"the {team_name}'s assists"
        else:
            raise ValueError(f"Unknown Stat {self.stat}")


def safe_to_int(val):
    return int(val if val != "" else 0)


class NbaPlayerExpression(Expression):
    """An expression that accepts an NBA player."""

    ID = "nba_player_expression"
    DISPLAY = "NBA Player"
    INPUT = [NbaPlayer.ID, NbaPlayerStat.ID]
    OUTPUT = "float"

    def __init__(self, player_id: str, stat: str):
        super().__init__(player_id, stat)
        self.player_id = player_id
        self.stat = stat

    def evaluate(self):
        game = get_nba_game(PLAYERS[self.player_id]["team_id"])
        game_stats = get_detailed_player_stats_for_game(game)
        player_stats = None
        for stat in game_stats["statistics"]:
            if stat["playerId"] == self.player_id:
                player_stats = stat
                break
        if player_stats is None:
            return 0

        value = 0
        if self.stat == "score":
            value = player_stats["points"]
        elif self.stat == "rebounds":
            value = player_stats["totReb"]
        elif self.stat == "fg":
            value = player_stats["fgm"]
        elif self.stat == "fga":
            value = player_stats["fga"]
        elif self.stat == "fgm":
            value = safe_to_int(player_stats["fga"]) - safe_to_int(player_stats["fgm"])
        elif self.stat == "tp":
            value = player_stats["tpm"]
        elif self.stat == "tpa":
            value = player_stats["tpa"]
        elif self.stat == "tpm":
            value = safe_to_int(player_stats["tpa"]) - safe_to_int(player_stats["tpm"])
        elif self.stat == "ft":
            value = player_stats["ftm"]
        elif self.stat == "fta":
            value = player_stats["fta"]
        elif self.stat == "ftm":
            value = safe_to_int(player_stats["fta"]) - safe_to_int(player_stats["ftm"])
        elif self.stat == "turnovers":
            value = player_stats["turnovers"]
        elif self.stat == "steals":
            value = player_stats["steals"]
        elif self.stat == "blocks":
            value = player_stats["blocks"]
        elif self.stat == "assists":
            value = player_stats["assists"]
        else:
            raise ValueError(f"Unknown Stat {self.stat}")
        return safe_to_int(value)

    def get_prompt(self):
        player_name = PLAYERS[self.player_id]["full_name"]
        if self.stat == "score":
            return f"{player_name}'s points"
        elif self.stat == "rebounds":
            return f"{player_name}'s rebounds"
        elif self.stat == "fg":
            return f"{player_name}'s field goals made"
        elif self.stat == "fga":
            return f"{player_name}'s field goals attempted"
        elif self.stat == "fgm":
            return f"{player_name}'s field goals missed"
        elif self.stat == "tp":
            return f"{player_name}'s 3 pointers made"
        elif self.stat == "tpa":
            return f"{player_name}'s 3 pointers attempted"
        elif self.stat == "tpm":
            return f"{player_name}'s 3 pointers missed"
        elif self.stat == "ft":
            return f"{player_name}'s free throws made"
        elif self.stat == "fta":
            return f"{player_name}'s free throws attempted"
        elif self.stat == "ftm":
            return f"{player_name}'s free throws missed"
        elif self.stat == "turnovers":
            return f"{player_name}'s turnovers"
        elif self.stat == "steals":
            return f"{player_name}'s steals"
        elif self.stat == "blocks":
            return f"{player_name}'s blocks"
        elif self.stat == "assists":
            return f"{player_name}'s assists"
        else:
            raise ValueError(f"Unknown Stat {self.stat}")


TYPES = [NbaTeam, NbaTeamStat, NbaPlayer, NbaPlayerStat]
AVALIABLE_EXPRESSIONS = [NbaTeamExpression, NbaPlayerExpression]
