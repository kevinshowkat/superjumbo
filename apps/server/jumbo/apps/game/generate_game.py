import random

from django.utils import timezone

from .models import Game, Prop
from .props.structured.expressions.nfl import (
    NflTeamExpression,
    NflPlayerExpression,
    NflPlayer,
    find_nfl_game,
)
from .props.structured.expressions.nba import (
    get_nba_teams_playing_today,
    get_nba_players_playing_today,
    get_nba_versus_today,
    NbaTeamExpression,
    NbaPlayer,
    NbaTeamStat,
    NbaPlayerStat,
    NbaPlayerExpression,
    NbaPlayer,
    NbaTeam,
)
from .props.structured.expressions.nba_data import PLAYERS
from .props.structured.expressions.core import GreaterThanExpression


NBA_METRIC_GROUPS = [
    {"player": ["score"],"team": ["tpa"]},
    {"team": ["score"]},
    {"player": ["tpa"]},
    {"player": ["blocks"]},
    {"player": ["steals"]},
    {"player": ["rebounds"]},
    {"player": ["assists"]},
    {"player": ["score"]},
]

NBA_PLAYERS = [
    "LeBron James",
    "Dwight Howard",
    "James Harden",
    "Chris Paul",
    "Damian Lillard",
    "Carmelo Anthony",
    "Russell Westbrook",
    "Giannis Antetokounmpo",
    "Spencer Dinwiddie",
    "DeAndre Jordan",
    "Joe Harris",
    "RJ Barrett",
    "JaVale McGee",
    "Marcus Morris",
    "Marcus Smart",
    "Jamal Murray",
    "Elfrid Payton",
    "Markelle Fultz",
    "Bobby Portis",
    "Luka Doncic",
    "Trae Young",
    "Bradley Beal",
    "Tobias Harris",
    "Anthony Davis",
    "Karl-Anthony Towns",
    "Kawhi Leonard",
    "Andre Iguodala",
    "Devin Booker",
    "Andrew Wiggins",
    "Kemba Walker",
    "Joel Embiid",
    "Buddy Hield",
    "DeMar DeRozan",
    "Jimmy Butler",
    "Bojan Bogdanovic",
    "Pascal Siakam",
    "Lou Williams",
    "Fred VanVleet",
    "Al Horford",
    "Evan Fournier",
    "Eric Bledsoe",
    "Eric Gordon",
    "Khris Middleton",
    "Serge Ibaka",
    "Dion Waiters",
    "Jayson Tatum",
    "Tacko Fall",
    "Bam Adebayo",
    "Gordon Hayward",
    "Andre Drummond",
    "Jaylen Brown",
    "Domantas Sabonis", 
    "Luka Doncic",
    "D'Angelo Russell",
    "Donovan Mitchell",
    "CJ McCollum",
    "Alex Caruso",
    "Aaron Gordon",
    "Ja Morant",
    "Duncan Robinson",
    "Derrick Rose",
    "Harrison Barnes",
    "Kendrick Nunn",
    "Mo Bamba",
    "Nikola Jokic",
    "Julius Randle",
    "Paul George",
    "Blake Griffin",
    "Kyle Lowry",
    "Kyle Kuzma",
    "John Collins",
    "Collin Sexton",
    "Draymond Green",
    "Rudy Gobert",
    "Victor Oladipo",
    "Brandon Ingram",
    "Zion Williamson",
    "Kristaps Porzingis",
    "Nikola Vucevic",
    "Lonzo Ball",
    "JJ Redick",
]



def generate_nba_prop(game, user, bias_team=None, bias_amount=0.8):
    """
    Generates a random NBA prop.
    
    This proceeds in several steps:

    1) Choose a metric group. Metric groups are metrics that apply to either teams or players
       that we think will have similar values. It wouldn't make sense to compare team points
       to player fouls. But it does make sense to compare player points to team three points.
    2) Choose a game. We'll only look at teams that are competing against each other today.
    3) For both the home and away team:
        a) Decide if we want to do a team or player stat.
            i) If a player stat, choose a random player on that team.
        b) Choose which stat we want to compare
    4) Group all of the above into a GreaterThan expression.
    
    """
    game_pairs = get_nba_versus_today()

    metric_group = random.choice(NBA_METRIC_GROUPS)

    game_pair = random.choice(game_pairs)

    # We may want to bias towards a specific team. In that case in bias_amount
    # of the cases we'll choose the bias team if it exists.
    if bias_team is not None and random.random() < bias_amount:
        for x in game_pairs:
            if bias_team in x:
                game_pair = x
                break

    expressions = []
    for team in game_pair:
        expression_kind = random.choice(list(metric_group.keys()))
        if expression_kind == "team":
            subject = team
            expression_type = NbaTeamExpression
        elif expression_kind == "player":
            subject = random.choice(
                [
                    key
                    for key, value in PLAYERS.items()
                    if value["team_id"] == team and value["full_name"] in NBA_PLAYERS
                ]
            )
            expression_type = NbaPlayerExpression

        metric = random.choice(metric_group[expression_kind])
        expressions.append(expression_type(subject, metric))
    expr = GreaterThanExpression(*expressions)
    return Prop.objects.create_structured(expression=expr, game=game, user=user)


# A list of metrics that have generally similar values.
NFL_METRIC_GROUPS = [
    {
        "team": ["tds", "turnovers", "punts"],
        "player": ["interceptions_thrown", "tds_thrown"],
    },
    {"team": ["penalties", "first_downs"]},
    {"team": ["possesion_time", "score"]},
    {"team": ["total_yds"], "player": ["passer_rating", "yards_thrown"]},
]


def generate_prop(game, user):
    """Generates a random rop."""

    import jumbo.apps.game.props.structured.expressions.nflgame_safe as nflgame

    games = find_nfl_game(None, True)
    if len(games) == 0:
        return None
    teams = [x.home for x in games] + [x.away for x in games]
    players = [
        x["id"]
        for x in NflPlayer.OPTIONS
        if nflgame.players[x["id"]].position == "QB"
        and nflgame.players[x["id"]].team in teams
    ]

    # Choose a metric group
    metric_group = random.choice(NFL_METRIC_GROUPS)

    expressions = []
    for _ in range(0, 2):
        # Choose a kind of expression supported by the metric group
        expression_kind = random.choice(list(metric_group.keys()))
        if expression_kind == "team":
            team = random.choice(teams)
            metric = random.choice(metric_group["team"])
            expressions.append(NflTeamExpression(team, metric))
        elif expression_kind == "player":
            player = random.choice(players)
            metric = random.choice(metric_group["player"])
            expressions.append(NflPlayerExpression(player, metric))

    expr = GreaterThanExpression(*expressions)
    return Prop.objects.create_structured(expression=expr, game=game, user=user)
