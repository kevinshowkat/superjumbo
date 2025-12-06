"""
This file contains all of the Structured prop components for the NFL.

We currently use nflgame to fetch the latest stats about teams, players,
and games.
"""
import datetime


from .expression import Expression

import jumbo.apps.game.props.structured.expressions.nflgame_safe as nflgame


def find_nfl_game(team=None, return_all=False):
    """Finds an nflgame for a given team."""
    # TODO: Find some sort of context object? Right now we just
    # hardcode our week calculations for the 2019 season.
    year = 2019
    week = datetime.datetime.now().isocalendar()[1] - 35
    if datetime.datetime.now().weekday() <= 1:
        week -= 1  # The week starts on Tuesday
    results = nflgame.games(year, week=week, home=team, away=team)
    if len(results):
        if return_all:
            return results
        if not results[0].game_over():
            raise ValueError(f"Game is still in progress for {team}")
        return results[0]
    raise ValueError(f"Could not find game for {team}")


class NflTeam:
    """This is a type that represents NFL teams."""

    ID = "nfl_team"
    DISPLAY = "Team Name"
    OPTIONS = [{"id": t[0], "display": t[3]} for t in nflgame.teams]


class NflPlayer:
    """For any expressions involving players, this type should be used as an input."""

    ID = "nfl_player"
    DISPLAY = "Player Name"
    OPTIONS = [
        {"id": key, "display": f"{val.name} ({val.team})"}
        for key, val in nflgame.players.items()
        if val.status == "ACT" and val.position in ["QB", "RB", "WR", "TE"]
    ]


class NflPlayerStat:
    """Stats that apply to players."""

    ID = "nfl_player_stat"
    DISPLAY = "Stat"
    OPTIONS = [
        {"id": "tds", "display": "Touchdowns"},
        {"id": "penalty_yds", "display": "Penalty Yards"},
        {"id": "rushing_att", "display": "Rush Attempts"},
        {"id": "rushing_yds", "display": "Rushing Yards"},
        {"id": "receptions", "display": "Receptions"},
        {"id": "passer_rating", "display": "Passer Rating"},
        {"id": "tds_thrown", "display": "Touchdowns Thrown"},
        {"id": "interceptions_thrown", "display": "Interceptions Thrown"},
        {"id": "penalties", "display": "Penalties"},
        {"id": "receiving_yds", "display": "Receiving Yards"},
        {"id": "passes_completed", "display": "Passesd Completed"},
        {"id": "pass_attempts", "display": "Pass attempts"},
        {"id": "yards_thrown", "display": "Yards Thrown"},
    ]


class NflTeamStat:
    """Stats that apply to teams."""

    ID = "nfl_team_stat"
    DISPLAY = "Stat"
    OPTIONS = [
        {"id": "score", "display": "Score"},
        {"id": "turnovers", "display": "Turnovers"},
        {"id": "total_yds", "display": "Total Yards"},
        {"id": "penalty_yds", "display": "Penalty Yards"},
        {"id": "first_downs", "display": "First Downs"},
        {"id": "penalties", "display": "Penalties"},
        {"id": "punts", "display": "Punts"},
        {"id": "possesion_time", "display": "Possesion Time (minutes)"},
        {"id": "tds", "display": "Touchdowns"},
    ]


class NflPlayerExpression(Expression):
    """
    Any expression that accepts a player as its main argument.
    """

    ID = "nfl_player_expression"
    DISPLAY = "NFL Player"
    INPUT = [NflPlayer.ID, NflPlayerStat.ID]
    OUTPUT = "float"

    def __init__(self, player_id: str, stat: str):
        super().__init__(player_id, stat)
        self.player_id = player_id
        self.stat = stat

    def evaluate(self):
        stats = self.get_player_stats()
        if stats is None:
            return 0

        if self.stat == "tds":
            return stats.tds
        elif self.stat == "penalty_yds":
            return stats.penalty_yds if hasattr(stats, "penalty_yds") else 0
        elif self.stat == "rushing_att":
            return stats.rushing_att if hasattr(stats, "rushing_att") else 0
        elif self.stat == "receptions":
            return stats.receiving_rec if hasattr(stats, "receiving_rec") else 0
        elif self.stat == "passer_rating":
            try:
                return stats.passer_rating()
            except ZeroDivisionError:
                return 0
        elif self.stat == "tds_thrown":
            return stats.passing_tds if hasattr(stats, "passing_tds") else 0
        elif self.stat == "interceptions_thrown":
            return stats.passing_ints if hasattr(stats, "passing_ints") else 0
        elif self.stat == "penalties":
            return stats.penalty if hasattr(stats, "penalty") else 0
        elif self.stat == "receiving_yds":
            return stats.receiving_yds if hasattr(stats, "receiving_yds") else 0
        elif self.stat == "passes_completed":
            return stats.passing_cmp if hasattr(stats, "passing_cmp") else 0
        elif self.stat == "pass_attempts":
            return stats.passing_att if hasattr(stats, "passing_att") else 0
        elif self.stat == "yards_thrown":
            return stats.passing_yds if hasattr(stats, "passing_yds") else 0
        elif self.stat == "rushing_yds":
            return stats.passing_yds if hasattr(stats, "rushing_yds") else 0

        raise ValueError(f"Unknown stat {self.stat}")

    def get_prompt(self):
        player_name = nflgame.players[self.player_id].full_name
        if self.stat == "tds":
            return f"{player_name}'s touchdowns"
        elif self.stat == "penalty_yds":
            return f"{player_name}'s penalty yards"
        elif self.stat == "rushing_att":
            return f"{player_name}'s rush attempts"
        elif self.stat == "receptions":
            return f"{player_name}'s receptions"
        elif self.stat == "passer_rating":
            return f"{player_name}'s passer rating"
        elif self.stat == "tds_thrown":
            return f"{player_name}'s touchdowns thrown"
        elif self.stat == "interceptions_thrown":
            return f"{player_name}'s interceptions thrown"
        elif self.stat == "penalties":
            return f"{player_name}'s penalties"
        elif self.stat == "receiving_yds":
            return f"{player_name}'s receiving yards"
        elif self.stat == "passes_completed":
            return f"{player_name}'s passes completed"
        elif self.stat == "pass_attempts":
            return f"{player_name}'s pass attempts"
        elif self.stat == "yards_thrown":
            return f"{player_name}'s yards thrown"
        elif self.stat == "rushing_yds":
            return f"{player_name}'s rushing yards"

        raise ValueError(f"Unknown stat {self.stat}")

    def get_player_stats(self):
        """
        Get stats for the given player.
        
        Note that this can return None if the player has no played in the given time.
        """
        # Step 1 is to find the player we care about.
        player = nflgame.players[self.player_id]
        # Step 2 is to see if we can find a game where the player was playing this week.
        game = find_nfl_game(player.team)
        # Step 3 iterate over the player stats and find the one we actually care about.
        for player_stats in game.max_player_stats():
            if (
                player_stats.player is not None
                and player_stats.player.gsis_id == player.gsis_id
            ):
                return player_stats
        return None


class NflTeamExpression(Expression):
    """
    Any expression that accepts a team as its main argument.
    """

    ID = "nfl_team_expression"
    DISPLAY = "NFL Team"
    INPUT = [NflTeam.ID, NflTeamStat.ID]
    OUTPUT = "float"

    def __init__(self, team_id, stat):
        super().__init__(team_id, stat)
        self.team_id = team_id
        self.stat = stat

    def evaluate(self):
        """Determine the number for the given game for this team."""
        if self.stat == "score":
            game, is_home = self.get_game_and_home()
            return game.score_home if is_home else game.score_away
        elif self.stat == "turnovers":
            return self.get_team_stats().turnovers
        elif self.stat == "penalty_yds":
            return self.get_team_stats().penalty_yds
        elif self.stat == "total_yds":
            return self.get_team_stats().total_yds
        elif self.stat == "first_downs":
            return self.get_team_stats().first_downs
        elif self.stat == "penalties":
            return self.get_team_stats().penalty_cnt
        elif self.stat == "punts":
            return self.get_team_stats().punt_cnt
        elif self.stat == "possesion_time":
            return self.get_team_stats().pos_time.total_seconds() / 60
        elif self.stat == "tds":
            # Really, they don't have touch downs on the stats? Whatever...
            game = find_nfl_game(self.team_id)
            return len(
                [x for x in game.scores if "- TD -" in x and f"{self.team_id} -" in x]
            )

        raise ValueError(f"Unknown stat {self.stat}")

    def get_prompt(self):
        team_name = [x for x in nflgame.teams if self.team_id in x][0][3]
        if self.stat == "score":
            return f"{team_name}'s score"
        elif self.stat == "turnovers":
            return f"{team_name}'s turnovers"
        elif self.stat == "penalty_yds":
            return f"{team_name}'s penalty yards"
        elif self.stat == "total_yds":
            return f"{team_name}'s total yards"
        elif self.stat == "first_downs":
            return f"{team_name}'s first downs"
        elif self.stat == "penalties":
            return f"{team_name}'s penalties"
        elif self.stat == "punts":
            return f"{team_name}'s punts"
        elif self.stat == "possesion_time":
            return f"{team_name}'s possesion time in minutes"
        elif self.stat == "tds":
            return f"{team_name}'s touchdowns"

        raise ValueError(f"Unknown stat {self.stat}")

    def get_team_stats(self):
        """Get all stats for the team."""
        game, is_home = self.get_game_and_home()
        return game.stats_home if is_home else game.stats_away

    def get_game_and_home(self):
        """Gets the game, and determines if the team is the home team."""
        game = find_nfl_game(self.team_id)
        return game, game.home == self.team_id


TYPES = [NflTeam, NflPlayer, NflTeamStat, NflPlayerStat]
AVALIABLE_EXPRESSIONS = [NflTeamExpression, NflPlayerExpression]
