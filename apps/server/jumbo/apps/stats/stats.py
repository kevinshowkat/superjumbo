import random

from datetime import datetime, date, timedelta
from pytz import timezone

from django.db.models import Sum
from django.contrib.auth.models import User

from jumbo.apps.game.models import Wager, Game, Prop, GameScore
from jumbo.apps.users.models import Group, Referral


ALL_STATS = {}
REFERRAL_BONUS = 500
MAX_REFERRALS_PER_WEEK = 2


def jumbo_stat(name, required=[]):
    """A decorator that allows stats in Jumbo."""

    def wrapper(func):
        """Wrapper handles the registration in the ALL_STATS dictionary."""

        def inner(stat_description):
            """Inner processes a stats_description into kwargs."""
            kwargs = {}
            kwargs_map = {"user": User, "group": Group, "game": Game, "prop": Prop}

            for key in kwargs_map:
                obj_id = stat_description.get(key, None)
                if obj_id is not None:
                    kwargs[key] = kwargs_map[key].objects.get(id=obj_id)

            for arg in required:
                if arg not in kwargs:
                    raise ValueError(f"Missing required argument '{arg}'")

            return func(**kwargs)

        ALL_STATS[name] = inner
        return inner

    return wrapper


def evaluate_stat(stat_description):
    """Evaluates a stat based on the description alone."""
    name = stat_description["name"]
    return ALL_STATS[name](stat_description)


def get_wager_queryset(game, group=None, prop=None, user=None):
    """Gets a wager queryset, limited by game and optionally group/prop."""
    queryset = Wager.objects.filter(prop__game=game)
    if group is not None:
        queryset = queryset.filter(group=group)
    if prop is not None:
        queryset = queryset.filter(prop=prop)
    if user is not None:
        queryset = queryset.filter(user=user)
    return queryset

def get_wager_queryset_week(user, game=None, group=None, prop=None):
    """Gets a wager queryset, limited by date"""
    queryset = Wager.objects.filter(user=user, created__range=[__start_of_last_week(), now()])
    if group is not None:
        queryset = queryset.filter(game=game)
    if prop is not None:
        queryset = queryset.filter(group=group)
    if user is not None:
        queryset = queryset.filter(prop=prop)
    return queryset

def get_all_wager_queryset(game=None, group=None, prop=None, user=None):
    """Gets a wager queryset, limited by game and optionally group/prop."""
    queryset = Wager.objects.filter(prop__game=game)
    if group is not None:
        queryset = queryset.filter(group=group)
    if prop is not None:
        queryset = queryset.filter(prop=prop)
    if user is not None:
        queryset = queryset.filter(user=user)
    return queryset


def __today():
    today = datetime.now(timezone("America/New_York"))
    return today


def __start_of_today():
    today = datetime.now(timezone("America/New_York"))
    return today.replace(hour=0, minute=0, second=0, microsecond=0)

def __24hours_ago():
    now = datetime.now(timezone("America/New_York"))
    return now - timedelta(days=1)

def __start_of_yesterday():
    today = __start_of_today()
    return today - timedelta(days=1)


def __start_of_week():
    today = __start_of_today()
    return today - timedelta(days=today.weekday())

def __start_of_last_week():
    today = __start_of_today()
    start_week = today - timedelta(days=today.weekday())
    return start_week - timedelta(weeks=1)


def __start_of_time():
    today = __start_of_today()
    start_week = today - timedelta(days=today.weekday())
    return start_week - timedelta(days=28)

def dayno(): 
    dayno = __today().weekday()
    return(dayno)


@jumbo_stat("num_games_created", required=["user"])
def num_games(user):
    return Game.objects.filter(user=user).count()


@jumbo_stat("num_games_played", required=["user"])
def num_games_played(user):
    """
    Returns the number of games this user has played in.

    A user has played in a game if they have at least one wager in that game.
    """

    wagers = Wager.objects.filter(user=user)
    games = set(x.prop.game for x in wagers)
    return len(games)

@jumbo_stat("num_games_played_yest")
def num_games_played_yest():
    """
    Returns the number of games this user has played in Monday this week.

    A user has played in a game if they have at least one wager in that game.
    """

    scores = GameScore.objects.filter(game__end_time__gte=__start_of_yesterday(), game__end_time__lte=__start_of_today)
    return len(scores)


@jumbo_stat("score_by_dow_mon", required=["user"])
def score_by_dow_mon(user, game=None, group=None, prop=None):
    """The total score accrued by a user by day of week"""

    scores_mon = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=__start_of_week() + timedelta(days=1))
    score_by_dow_mon = sum(gs.score for gs in scores_mon)/100
    return(score_by_dow_mon) if dayno() >= 0 else None


@jumbo_stat("score_by_dow_tue", required=["user"])
def score_by_dow_tue(user, game=None, group=None, prop=None):
    """The total score accrued by a user by day of week"""
    scores_tue = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=__start_of_week() + timedelta(days=2))
    score_by_dow_tue = sum(gs.score for gs in scores_tue)/100
    return(score_by_dow_tue) if dayno() >= 1 else None



@jumbo_stat("score_by_dow_wed", required=["user"])
def score_by_dow_wed(user, game=None, group=None, prop=None):
    """The total score accrued by a user by day of week"""
    scores_wed = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=__start_of_week() + timedelta(days=3))
    score_by_dow_wed = sum(gs.score for gs in scores_wed)/100
    return(score_by_dow_wed) if dayno() >= 2 else None


@jumbo_stat("score_by_dow_thu", required=["user"])
def score_by_dow_thu(user, game=None, group=None, prop=None):
    """The total score accrued by a user by day of week"""
    scores_thu = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=__start_of_week() + timedelta(days=4))
    score_by_dow_thu = sum(gs.score for gs in scores_thu)/100
    return(score_by_dow_thu) if dayno() >= 3 else None


@jumbo_stat("score_by_dow_fri", required=["user"])
def score_by_dow_fri(user, game=None, group=None, prop=None):
    """The total score accrued by a user by day of week"""
    scores_fri = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=__start_of_week() + timedelta(days=5))
    score_by_dow_fri = sum(gs.score for gs in scores_fri)/100
    return(score_by_dow_fri) if dayno() >= 4 else None

@jumbo_stat("score_by_dow_sat", required=["user"])
def score_by_dow_sat(user, game=None, group=None, prop=None):
    """The total score accrued by a user by day of week"""
    scores_sat = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=__start_of_week() + timedelta(days=6))
    score_by_dow_sat = sum(gs.score for gs in scores_sat)/100
    return(score_by_dow_sat) if dayno() >= 5 else None

@jumbo_stat("score_by_dow_sun", required=["user"])
def score_by_dow_sun(user, game=None, group=None, prop=None):
    """The total score accrued by a user by day of week"""
    scores_sun = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=__start_of_week() + timedelta(days=7))
    score_by_dow_sun = sum(gs.score for gs in scores_sun)/100
    return(score_by_dow_sun) if dayno() >= 6 else None





@jumbo_stat("num_games_played_mon", required=["user"])
def num_games_played_mon(user):
    """
    Returns the number of games this user has played in Monday this week.

    A user has played in a game if they have at least one wager in that game.
    """
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=(__start_of_week() + timedelta(days=1)))
    return len(scores)



@jumbo_stat("num_games_played_tue", required=["user"])
def num_games_played_tue(user):
    """
    Returns the number of games this user has played in Tuesday this week.

    A user has played in a game if they have at least one wager in that game.
    """

    scores = GameScore.objects.filter(user=user, game__end_time__gte=(__start_of_week() + timedelta(days=1)), game__end_time__lte=(__start_of_week() + timedelta(days=2)))
    return len(scores)

@jumbo_stat("num_games_played_wed", required=["user"])
def num_games_played_wed(user):
    """
    Returns the number of games this user has played in Wednesday this week.

    A user has played in a game if they have at least one wager in that game.
    """
    scores = GameScore.objects.filter(user=user, game__end_time__gte=(__start_of_week() + timedelta(days=2)), game__end_time__lte=(__start_of_week() + timedelta(days=3)))
    return len(scores)



@jumbo_stat("num_games_played_thu", required=["user"])
def num_games_played_thu(user):
    """
    Returns the number of games this user has played in Thursday this week.

    A user has played in a game if they have at least one wager in that game.
    """
    scores = GameScore.objects.filter(user=user, game__end_time__gte=(__start_of_week() + timedelta(days=3)), game__end_time__lte=(__start_of_week() + timedelta(days=4)))
    return len(scores)



@jumbo_stat("num_games_played_fri", required=["user"])
def num_games_played_fri(user):
    """
    Returns the number of games this user has played in Friday this week.

    A user has played in a game if they have at least one wager in that game.
    """

    scores = GameScore.objects.filter(user=user, game__end_time__gte=(__start_of_week() + timedelta(days=4)), game__end_time__lte=(__start_of_week() + timedelta(days=5)))
    return len(scores)


@jumbo_stat("num_games_played_sat", required=["user"])
def num_games_played_sat(user):
    """
    Returns the number of games this user has played in Saturday this week.

    A user has played in a game if they have at least one wager in that game.
    """
    scores = GameScore.objects.filter(user=user, game__end_time__gte=(__start_of_week() + timedelta(days=5)), game__end_time__lte=(__start_of_week() + timedelta(days=6)))
    return len(scores)


@jumbo_stat("num_games_played_sun", required=["user"])
def num_games_played_sun(user):
    """
    Returns the number of games this user has played in Sunday this week.

    A user has played in a game if they have at least one wager in that game.
    """

    scores = GameScore.objects.filter(user=user, game__end_time__gte=(__start_of_week() + timedelta(days=6)), game__end_time__lte=(__start_of_week() + timedelta(days=7)))
    return len(scores)




@jumbo_stat("num_bets_placed", required=["user"])
def num_bets_placed(user):
    """
    Returns the number of bets this user has placed in.
    """

    wagers = Wager.objects.filter(user=user)
    return len(wagers)

@jumbo_stat("num_wagers_this_week", required=["user"])
def num_wagers_this_week(user):
    """The total wagers that the user has placed on props."""
    return Wager.objects.filter(user=user, created__range=[__start_of_last_week(), now()]).count()



@jumbo_stat("num_wagers_on_props", required=["user"])
def num_wagers_on_props(user):
    """The total wagers that the user has placed on props."""
    return Wager.objects.filter(user=user).count()


@jumbo_stat("num_props_created", required=["user"])
def num_props_created(user):
    """Returns the number of props created by this user."""
    return Prop.objects.filter(user=user).count()


@jumbo_stat("num_wagers_on_created_props", required=["user"])
def num_wagers_on_created_props(user):
    """The total wagers that have been placed on props you created."""
    return Wager.objects.filter(prop__user=user).count()


@jumbo_stat("num_props", required=["game"])
def num_props(game):
    """The number of props in a game."""
    return game.prop_set.count()


@jumbo_stat("num_groups", required=["game"])
def num_groups(game):
    """The number of groups which have placed wagers in this game."""
    return len(
        set(
            x.group
            for x in Wager.objects.filter(prop__game=game).select_related("group")
            if x.group is not None
        )
    )


@jumbo_stat("num_players", required=["game"])
def num_players(game):
    """The number of players in a game."""
    return len(
        set(
            x.user for x in Wager.objects.filter(prop__game=game).select_related("user")
        )
    )

@jumbo_stat("num_players_this_week")
def num_players_this_week():
    """The number of players  this week"""
    wagers = Wager.objects.filter(created__range=[__start_of_last_week(), today()]).count
    return wagers

@jumbo_stat("num_wagers", required=["game"])
def num_wagers(game, group=None, prop=None, user=None):
    """The number of wagers placed in a game. Takes in an optional group and prop."""
    return get_wager_queryset(game, group, prop, user).count()

@jumbo_stat("num_wagers_all")
def num_wagers(game=None, group=None, prop=None, user=None):
    """The number of wagers placed in a game. Takes in an optional group and prop."""
    return get_wager_queryset(game, group, prop, user).count()


@jumbo_stat("total_amount_wagered", required=["game"])
def total_amount_wagered(game, group=None, prop=None, user=None):
    """The total amount wagered. Takes in an optional group and prop."""
    amount = get_wager_queryset(game, group, prop, user).aggregate(Sum("amount"))[
        "amount__sum"
    ]
    return amount if amount is not None else 0

@jumbo_stat("user_amount_wagered", required=["user"])
def user_amount_wagered(game, group=None, prop=None, user=None):
    """The total amount a user wagered this week. Takes in an optional group and prop."""
    amount = get_wager_queryset(game, group, prop, user).aggregate(Sum("amount"))[
        "amount__sum"
    ]
    return amount if amount is not None else 0


@jumbo_stat("this_week_wagered_all")
def this_week_wagered_all():
    """Determines the weekly total amount wagered."""
    wagers = Wager.objects
    return sum(wager.amount for wager in wagers)



@jumbo_stat("num_positive_wagers", required=["game"])
def num_positive_wagers(game, group=None, prop=None):
    """The number of wagers placed in a game with a prediction of "true". Takes in an optional group and prop."""
    return get_wager_queryset(game, group, prop).filter(prediction=True).count()

@jumbo_stat("pct_positive_wagers", required=["game"])
def pct_positive_wagers(game, group=None, prop=None):
    """The percentage of positive wagers placed in a game with a prediction of "true". Takes in an optional group and prop."""
    return 100*get_wager_queryset(game, group, prop).filter(prediction=True).count()//get_wager_queryset(game, group, prop).count()

@jumbo_stat("pct_positive_wagers_all2")
def pct_positive_wagers_all2():
    """The percentage of positive wagers placed in a game with a prediction of "true" all time. Takes in an optional group and prop."""
    wagers_total = Wager.objects.filter(created__gte=__start_of_yesterday())
    return len(wagers_total) if len(wagers_total) is not None else 0


@jumbo_stat("pct_positive_wagers_all")
def pct_positive_wagers_all():
    """The percentage of positive wagers placed in a game with a prediction of "true" all time. Takes in an optional group and prop."""
    wagers_true = Wager.objects.filter(created__gte=__start_of_week(), prediction=True)
    wagers_total = Wager.objects.filter(created__gte=__start_of_week())
    return len(wagers_total) if len(wagers_total) is not None else 0


@jumbo_stat("pct_positive_wagers_lw")
def pct_positive_wagers_lw():
    """The percentage of positive wagers placed in a game with a prediction of "true" all time. Takes in an optional group and prop."""
    wagers_true = Wager.objects.filter(created__gte=__start_of_last_week(), prediction=True)
    wagers_total = Wager.objects.filter(created__gte=__start_of_last_week())
    wagers_true_sum = sum(wager.amount for wager in wagers_true)
    wagers_total_sum = sum(wager.amount for wager in wagers_total)
    return len(wagers_total) if len(wagers_total) is not None else 0


@jumbo_stat("pct_positive_wagers_all_true")
def pct_positive_wagers_all_true():
    """The percentage of positive wagers placed in a game with a prediction of "true" all time. Takes in an optional group and prop."""
    wagers_true = Wager.objects.filter(created__gte=__start_of_week(), prediction=True)
    wagers_total = Wager.objects.filter(created__gte=__start_of_week())
    wagers_true_sum = sum(wager.amount for wager in wagers_true)
    wagers_total_sum = sum(wager.amount for wager in wagers_total)
    return round(wagers_true_sum/wagers_total_sum * 100)

@jumbo_stat("pct_positive_wagers_all_true_dollar")
def pct_positive_wagers_all_true_dollar():
    """The percentage of positive wagers placed in a game with a prediction of "true" all time. Takes in an optional group and prop."""
    wagers_true = Wager.objects.filter(created__gte=__start_of_week(), prediction=True)
    wagers_total = Wager.objects.filter(created__gte=__start_of_week())
    wagers_true_sum = sum(wager.amount for wager in wagers_true)
    wagers_total_sum = sum(wager.amount for wager in wagers_total)
    return wagers_total_sum if wagers_total_sum is not None else 0


@jumbo_stat("users_wagers_weekly")
def users_wagers_weekly():
    """The percentage of positive wagers placed in a game with a prediction of "true" all time. Takes in an optional group and prop."""
    wagers_true = Wager.objects.filter(created__gte=__start_of_week()).count
    return wagers_true


@jumbo_stat("total_positive_amount_wagered", required=["game"])
def total_positive_amount_wagered(game, group=None, prop=None):
    """The total amount wagered with a prediction of "true". Takes in an optional group and prop."""
    amount = (
        get_wager_queryset(game, group, prop)
        .filter(prediction=True)
        .aggregate(Sum("amount"))["amount__sum"]
    )
    return amount if amount is not None else 0

@jumbo_stat("pct_positive_amount_wagered", required=["game"])
def pct_positive_amount_wagered(game, group=None, prop=None):
    """The percentage wagered with a prediction of "true". Takes in an optional group and prop."""
    return (100*get_wager_queryset(game, group, prop).filter(prediction=True).aggregate(Sum("amount"))["amount__sum"]//get_wager_queryset(game, group, prop).aggregate(Sum("amount"))["amount__sum"]) if (get_wager_queryset(game, group, prop).filter(prediction=True).aggregate(Sum("amount"))["amount__sum"]) is not None else 0


@jumbo_stat("pct_negative_amount_wagered", required=["game"])
def pct_positive_amount_wagered(game, group=None, prop=None):
    """The percentage wagered with a prediction of "false". Takes in an optional group and prop."""
    return (100*get_wager_queryset(game, group, prop).filter(prediction=False).aggregate(Sum("amount"))["amount__sum"]//get_wager_queryset(game, group, prop).aggregate(Sum("amount"))["amount__sum"]) if (get_wager_queryset(game, group, prop).filter(prediction=False).aggregate(Sum("amount"))["amount__sum"]) is not None else 0


@jumbo_stat("pct_positive_delta", required=["game"])
def pct_positive_delta(game, group=None, prop=None):
    # return (100*(get_wager_queryset(game, group, prop).filter(prediction=True).aggregate(Sum("amount"))["amount__sum"]//get_wager_queryset(game, group, prop).aggregate(Sum("amount"))["amount__sum"]-get_wager_queryset(game, group, prop).filter(prediction=True).count()//get_wager_queryset(game, group, prop).count())) if (100*get_wager_queryset(game, group, prop).filter(prediction=True).aggregate(Sum("amount"))["amount__sum"]//get_wager_queryset(game, group, prop).aggregate(Sum("amount"))["amount__sum"]) is not None else 0
    pct_positive_amount_wagered = (100*get_wager_queryset(game, group, prop).filter(prediction=True).aggregate(Sum("amount"))["amount__sum"]//get_wager_queryset(game, group, prop).aggregate(Sum("amount"))["amount__sum"]) if (get_wager_queryset(game, group, prop).filter(prediction=True).aggregate(Sum("amount"))["amount__sum"]) is not None else 0
    pct_positive_wagers = 100*get_wager_queryset(game, group, prop).filter(prediction=True).count()//get_wager_queryset(game, group, prop).count()
    return abs(pct_positive_amount_wagered-pct_positive_wagers)

@jumbo_stat("lifetime_score_total", required=["user"])
def lifetime_score_total(user):
    """Determines the total sum of a user's game scores."""
    scores = GameScore.objects.filter(user=user)
    return sum(gs.score for gs in scores)


@jumbo_stat("weekly_games_total", required=["user"])
def weekly_games_total(user):
    """Determines the total number of game scores from this week"""
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week())
    return len(scores)

@jumbo_stat("weekly_games_total_lw", required=["user"])
def weekly_games_total_lw(user):
    """Determines the total number of game scores from this week"""
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_last_week(), game__end_time__lte=__start_of_week())
    return len(scores)

@jumbo_stat("weekly_score_total", required=["user"])
def weekly_score_total(user):
    """Determines the total sum of a user's game scores from the past week."""
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week())
    referral_number = evaluate_stat({"name": "this_week_referral_number", "user": user.id})
    referral_bonus = referral_number * REFERRAL_BONUS
    return sum(gs.score for gs in scores) + referral_bonus


@jumbo_stat("score_per_game_this_week", required=["user"])
def score_per_game_this_week(user):
    """Determines the total sum of a user's game scores from the past week."""
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week())
    num_scores = len(scores)
    sum_scores = sum(gs.score for gs in scores)
    return round(sum_scores/num_scores)

@jumbo_stat("score_per_game_last_week", required=["user"])
def score_per_game_last_week(user):
    """Determines the total sum of a user's game scores from the past week."""
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_last_week(), game__end_time__lte=__start_of_week())
    num_scores = len(scores)
    sum_scores = sum(gs.score for gs in scores)
    return round(sum_scores/num_scores)

    

@jumbo_stat("last_weekly_score_total", required=["user"])
def last_weekly_score_total(user):
    """Determines the total sum of a user's game scores from the past week."""
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_last_week(), game__end_time__lte=__start_of_week())
    referral_number = evaluate_stat({"name": "last_week_referral_number", "user": user.id})
    referral_bonus = referral_number * REFERRAL_BONUS
    return sum(gs.score for gs in scores) + referral_bonus


@jumbo_stat("yesterday_score_total", required=["user"])
def yesterday_score_total(user):
    """Determines the total sum of a user's game scores from the previous day."""
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__24hours_ago())
    return sum(gs.score for gs in scores)


@jumbo_stat("act_yesterday_score_total", required=["user"])
def act_yesterday_score_total(user):
    """Determines the total sum of a user's game scores from the previous day."""
    scores = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_yesterday(), game__end_time__lte=__start_of_today())
    return sum(gs.score for gs in scores)

@jumbo_stat("yesterday_change_pct", required=["user"])
def yesterday_change_pct(user):
    """Determines the total sum of a user's game scores from the previous day."""
    scores_yest = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_yesterday(),game__end_time__lte=__start_of_today())
    scores_week = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_week(), game__end_time__lte=__start_of_today())
    if len(scores_week) == 0:
        return 0
    return round((sum(gs.score for gs in scores_yest)/abs(sum(gs.score for gs in scores_week)))*100, 1)


@jumbo_stat("yesterday_change", required=["user"])
def yesterday_change(user):
    """Determines the total sum of a user's game scores from the previous day."""
    scores_yest = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_yesterday(), game__end_time__lte=__start_of_today())
    return sum(gs.score for gs in scores_yest)


@jumbo_stat("my_game_score", required=["user", "game"])
def my_game_score(user, game):
    """Determines the total sum of a user's game scores from the previous day."""
    scores = GameScore.objects.filter(user=user, game=game)
    if len(scores) == 0:
        return None
    return sum (gs.score for gs in scores)


@jumbo_stat("win_loss_this_week", required=["user"])
def win_loss_this_week(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__gte=__start_of_week(), prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__gte=__start_of_week(), prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__gte=__start_of_week(), prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__gte=__start_of_week(), prediction=False, prop__result=False).count()
    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true
    incorrect_wagers = all_wagers - correct_wagers
    return(str(correct_wagers) +str('-') + str(incorrect_wagers))



@jumbo_stat("hit_ratio_this_week", required=["user"])
def hit_ratio_this_week(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__gte=__start_of_week(), prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__gte=__start_of_week(), prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__gte=__start_of_week(), prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__gte=__start_of_week(), prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round((correct_wagers/all_wagers) * 100, 1)


@jumbo_stat("hit_ratio_mon", required=["user"])
def hit_ratio_mon(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__range=[__start_of_week(), __start_of_week()+ timedelta(days=1)], prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__range=[__start_of_week(), __start_of_week()+ timedelta(days=1)], prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__range=[__start_of_week(), __start_of_week()+ timedelta(days=1)], prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__range=[__start_of_week(), __start_of_week()+ timedelta(days=1)], prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round(correct_wagers/all_wagers * 100)

@jumbo_stat("hit_ratio_tue", required=["user"])
def hit_ratio_tue(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=1), __start_of_week()+ timedelta(days=2)], prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=1), __start_of_week()+ timedelta(days=2)], prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=1), __start_of_week()+ timedelta(days=2)], prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=1), __start_of_week()+ timedelta(days=2)], prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round(correct_wagers/all_wagers * 100)

@jumbo_stat("hit_ratio_wed", required=["user"])
def hit_ratio_wed(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=2), __start_of_week()+ timedelta(days=3)], prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=2), __start_of_week()+ timedelta(days=3)], prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=2), __start_of_week()+ timedelta(days=3)], prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=2), __start_of_week()+ timedelta(days=3)], prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round(correct_wagers/all_wagers * 100)

@jumbo_stat("hit_ratio_thu", required=["user"])
def hit_ratio_thu(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=3), __start_of_week()+ timedelta(days=4)], prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=3), __start_of_week()+ timedelta(days=4)], prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=3), __start_of_week()+ timedelta(days=4)], prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=3), __start_of_week()+ timedelta(days=4)], prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round(correct_wagers/all_wagers * 100)

@jumbo_stat("hit_ratio_fri", required=["user"])
def hit_ratio_fri(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=4), __start_of_week()+ timedelta(days=5)], prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=4), __start_of_week()+ timedelta(days=5)], prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=4), __start_of_week()+ timedelta(days=5)], prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=4), __start_of_week()+ timedelta(days=5)], prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round(correct_wagers/all_wagers * 100)


@jumbo_stat("hit_ratio_sat", required=["user"])
def hit_ratio_sat(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=5), __start_of_week()+ timedelta(days=6)], prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=5), __start_of_week()+ timedelta(days=6)], prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=5), __start_of_week()+ timedelta(days=6)], prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=5), __start_of_week()+ timedelta(days=6)], prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round(correct_wagers/all_wagers * 100)

@jumbo_stat("hit_ratio_sun", required=["user"])
def hit_ratio_sun(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=6), __start_of_week()+ timedelta(days=7)], prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=6), __start_of_week()+ timedelta(days=7)], prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=6), __start_of_week()+ timedelta(days=7)], prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__range=[__start_of_week()+ timedelta(days=6), __start_of_week()+ timedelta(days=7)], prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round(correct_wagers/all_wagers * 100)



@jumbo_stat("hit_ratio_last_week", required=["user"])
def hit_ratio_last_week(user):
    """Count of wagers that are correct"""
    wagers_true_false = Wager.objects.filter(user=user, created__range=[__start_of_last_week(), __start_of_week()], prediction=True, prop__result=False).count()
    wagers_false_true = Wager.objects.filter(user=user, created__range=[__start_of_last_week(), __start_of_week()], prediction=False, prop__result=True).count()
    wagers_true_true = Wager.objects.filter(user=user, created__range=[__start_of_last_week(), __start_of_week()], prediction=True, prop__result=True).count()
    wagers_false_false = Wager.objects.filter(user=user, created__range=[__start_of_last_week(), __start_of_week()], prediction=False, prop__result=False).count()

    

    correct_wagers = wagers_true_true + wagers_false_false
    all_wagers = wagers_true_true + wagers_false_false + wagers_true_false +wagers_false_true

    if all_wagers == 0:
        return 0
    if correct_wagers == 0:
        return 0
    else:
        return round(correct_wagers/all_wagers * 100, 1)

    # return len(x for x in wagers if x.prediction == x.prop.result)



@jumbo_stat("lifetime_wagered", required=["user"])
def lifetime_wagered(user):
    """Determines the liftime total amount wagered by a user."""
    wagers = Wager.objects.filter(user=user)
    return sum(wager.amount for wager in wagers)


@jumbo_stat("lifetime_profit", required=["user"])
def lifetime_profit(user):
    """Determines the liftime total profit by a user."""
    wagers = Wager.objects.filter(user=user)
    scores = GameScore.objects.filter(user=user)
    return sum(gs.score for gs in scores)-sum(wager.amount for wager in wagers)


@jumbo_stat("last_week_referral_number", required=["user"])
def last_week_referral_number(user):
    """Determines the number of referrals by user last week."""
    referral_number = Referral.objects.filter(referred_by=user.username,
                                              referral_time__range=[__start_of_last_week(),
                                                                    __start_of_week()]).count()
    referral_number = min(referral_number, MAX_REFERRALS_PER_WEEK)

    referral_number += min(1,
                           Referral.objects.filter(referred_user=user.username,
                               referral_time__range=[__start_of_last_week(),
                                                     __start_of_week()]).count())
    return referral_number


@jumbo_stat("this_week_referral_number", required=["user"])
def this_week_referral_number(user):
    """Determines the number of referrals by user this week."""
    referral_number = Referral.objects.filter(referred_by=user.username,
                                              referral_time__gte=__start_of_week()).count()
    referral_number = min(referral_number, MAX_REFERRALS_PER_WEEK)

    referral_number += min(1, Referral.objects.filter(referred_user=user.username,
                                                      referral_time__gte=__start_of_week()).count())
    return referral_number


@jumbo_stat("last_week_wagered", required=["user"])
def last_week_wagered(user):
    """Determines the weekly total amount wagered by a user."""
    wagers = Wager.objects.filter(user=user, created__range=[__start_of_last_week(), __start_of_week()])
    return sum(wager.amount for wager in wagers)


@jumbo_stat("yesterday_wagered", required=["user"])
def yesterday_wagered(user):
    """Determines the total amount wagered by a user yesterday."""
    wagers = Wager.objects.filter(
        user=user, created__range=[__start_of_yesterday(), __start_of_today()]
    )
    return sum(wager.amount for wager in wagers)

@jumbo_stat("today_wagered", required=["user"])
def today_wagered(user):
    """Determines the total amount wagered by a user today."""
    wagers = Wager.objects.filter(
        user=user, created__gte=__start_of_today()
    )
    return sum(wager.amount for wager in wagers)

@jumbo_stat("last_week_efficiency_ratio", required=["user"])
def last_week_efficiency_ratio(user):
    """Determines the liftime total profit by a user."""
    wagers_set = Wager.objects.filter(user=user, created__range=[__start_of_last_week(), __start_of_week()])
    wagers = sum(wager.amount for wager in wagers_set)
    scores_set = GameScore.objects.filter(user=user, game__end_time__gte=__start_of_last_week(), game__end_time__lte=__start_of_week())
    scores = sum(gs.score for gs in scores_set)
    return round(scores/wagers * 100, 1)


@jumbo_stat("game_winner", required=["game"])
def game_winner(game):
    """Determines the username/group name of the game winner. If there is no winner returns None."""
    scores = GameScore.objects.filter(game=game).order_by("-score")

    if len(scores) == 0:
        return None

    max_scores = []
    for score in scores:
        if len(max_scores) == 0 or max_scores[0].score == score.score:
            max_scores.append(score)
        else:
            break

    if len(max_scores) == 0:
        return None
    elif len(max_scores) == 1:
        max_score = max_scores[0]
    else:
        # We need to do a tie break here. Tie breaking is done by choosing the user/group that
        # has the earliest wager (regardless of whether or not that wager was correct).
        seeded_random = random.Random(game.id)
        max_score = seeded_random.choice(sorted(max_scores, key=lambda x: x.id))

    max_name = (
        max_score.user.username if max_score.user is not None else max_score.group.name
    )
    return max_name


@jumbo_stat("lifetime_win_count", required=["user"])
def lifetime_win_count(user):
    """Determines the total number of games where the player was the winner."""
    scores = GameScore.objects.filter(user=user)

    wins = filter(
        lambda gs: evaluate_stat({"name": "game_winner", "game": gs.game_id})
        == user.username,
        scores,
    )
    return len(list(wins))


@jumbo_stat("lifetime_points_won", required=["user"])
def lifetime_points_won(user):
    """Determines the total number of points (💸) won by the player."""
    scores = GameScore.objects.filter(user=user, game__is_cash_prize=False)
    wins = filter(
        lambda gs: evaluate_stat({"name": "game_winner", "game": gs.game_id})
        == user.username,
        scores,
    )

    # TODO: refactor to only do a single query and not loop so much
    total = 0
    for win in wins:
        props = Prop.objects.filter(game_id=win.game_id)
        for prop in props:
            wagers = Wager.objects.filter(prop=prop)
            total += sum(wager.amount for wager in wagers)
    return total


@jumbo_stat("num_wagers_on_user_props", required=["user"])
def num_wagers_on_user_props(user):
    """Determines the number of wagers that have been made on props created by a user."""
    return Wager.objects.filter(prop__user=user,created__range=[__start_of_week(), __start_of_today()]).count()


@jumbo_stat("last_week_wagered_on_your_props", required=["user"])
def last_week_wagered_on_your_props(user):
    """Determines the amount wagered on props for a specific user."""
    amount = Wager.objects.filter(prop__user=user, created__gte=__start_of_time()).aggregate(Sum("amount"))[
        "amount__sum"
    ]
    return amount if amount is not None else 0
