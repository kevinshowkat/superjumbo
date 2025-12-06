"""
This file contains all of the code needed for enforcing game logic.

The game policy can dictate how many points can be wagered, how
wagers are scored, how multipliers are calculated, etc.
"""

import statistics
import math
import random
import decimal
import numpy as np

from django.db.models import Sum
from jumbo.apps.game.models import Wager, Game
from jumbo.apps.users.models import Group

def round_of_rating(number):
    """Round a number to the closest half integer.
    >>> round_of_rating(1.3)
    1.5
    >>> round_of_rating(2.6)
    2.5
    >>> round_of_rating(3.0)
    3.0
    >>> round_of_rating(4.1)
    4.0"""

    return round(number * 20) / 20


def get_max_prop_wager_amount(prop, user) -> int:
    """
    Determines the maximum amount a user can wager on a prop.

    For WIS games, the wagers draw from a fixed pot. That means
    that we sum up all of the other wagers made in this game
    (excluding the wagers made on the current prop) and subtract
    that from the maximum_amount.
    """

    maximum_amount = 100
    if user.profile.group is not None:
        group_size = user.profile.group.users.count()
        maximum_amount = int(math.log(group_size + 1) * 144.3)

    if prop.game.game_type == Game.COOPERATIVE_PLAY:
        return maximum_amount

    # Get all wagers on this game
    wagers = Wager.objects.filter(user=user, prop__game=prop.game)
    wagers = wagers.exclude(prop=prop)

    currently_wagered = sum(w.amount for w in wagers)
    return maximum_amount - currently_wagered


def get_multiplier(prop) -> int:
    """
    Gets the multiplier for a given prop.

    Multipliers are based on the amount wagered, as well as how
    contested the prop is.
    """

    wager_sum_predict_true = Wager.objects.filter(prop__game=prop.game, prop=prop, prediction=True).aggregate(Sum("amount"))["amount__sum"]
    if wager_sum_predict_true is None:
        wager_sum_predict_true = 0

    wager_sum_predict_false = Wager.objects.filter(prop__game=prop.game, prop=prop, prediction=False).aggregate(Sum("amount"))["amount__sum"]
    if wager_sum_predict_false is None:
        wager_sum_predict_false = 0


    wager_sum_total = wager_sum_predict_true + wager_sum_predict_false
    if wager_sum_total <= 200:
        return 1

    split_percentage = wager_sum_predict_true / wager_sum_total
    def pseudo_norm(x, max_value, mean, sd):
        return 2 * max_value / (1 + np.exp(((x - mean) / sd) ** 2))


    max_multiplier = pseudo_norm(wager_sum_total, 3, 800, 320) + pseudo_norm(wager_sum_total, 2, 800, 1600)


    max_multiplier = max(0.05, max_multiplier)

    multiplier = (pseudo_norm(split_percentage, 0.6 * max_multiplier, 0.5, 0.075) +
                  pseudo_norm(split_percentage, 0.4 * max_multiplier, 0.5, 0.25))
    multiplier = max(0.05, multiplier)

    return round_of_rating(multiplier*0.6)


def get_total_wagered(game) -> int:
    
    amount = wagers_queryset.filter(game=prop.game).aggregate(Sum("amount"))[
        "amount__sum"
    ]
    return amount if amount is not None else 0


def get_consensus(wagers, group_size=None) -> bool:
    """
    Determines if a group of wagers has reached a consensus.

    A set of wagers has a consensus if 50% + 1 of the wagers
    have the same prediction. If group size is specified, we will
    use that for the denominator when considering percentages.

    If no consensus was reached returns None.
    """

    if len(wagers) == 0:
        return None

    if group_size is None:
        group_size = len(wagers)

    predictions = {}
    for wager in wagers:
        if not wager.prediction in predictions:
            predictions[wager.prediction] = 0
        predictions[wager.prediction] += 1
    for prediction in predictions:
        if predictions[prediction] > (group_size / 2):
            return prediction
    return None


def get_final_wager_amount(wagers, group) -> int:
    """
    Determines the final wager amount for a group of wagers.

    This value can be altered by the group policy.
    """

    if len(wagers) == 0:
        return 0

    amounts = [x.amount for x in wagers]
    if group is not None and group.scoring == Group.SCORING_MEDIAN:
        return int(statistics.median(amounts))
    else:
        return int(statistics.mean(amounts))


def get_prop_score(game, prop, wagers_queryset, group_size, group=None, user=None):
    """Gets the score for a single prop."""
    wagers = wagers_queryset.filter(prop=prop)
    consensus = get_consensus(wagers, group_size)
    bet = get_final_wager_amount(wagers, group)
    score = 0
    if consensus is not None:
        if consensus == prop.result:
            score = bet * get_multiplier(prop)
        else:
            score = -bet * get_multiplier(prop)
    return score, {"prop": prop.id, "consensus": consensus, "bet": bet, "score": score}


def get_game_score(game, group=None, user=None):
    """Get the final score for a group/user."""
    if user is not None:
        base_queryset = Wager.objects.filter(user=user, group=None)
        group_size = 1
    if group is not None:
        base_queryset = Wager.objects.filter(group=group)
        group_size = group.users.count()

    props = game.prop_set.all()
    final_score = 0
    score_details = []
    for prop in props:
        score, details = get_prop_score(
            game, prop, base_queryset, group_size, group=group, user=None
        )
        final_score += score
        score_details.append(details)

    return final_score, score_details
