# Create your tasks here
from __future__ import absolute_import, unicode_literals

import logging

from celery import shared_task
from django.contrib.auth.models import User

from jumbo.apps.push.utils import send_notification

from jumbo.apps.game import models

logger = logging.getLogger(__name__)


@shared_task
def notify_game_scored(user_id, game_id):
    user = User.objects.get(id=user_id)
    send_notification(
        user,
        f"A game you played has been graded",
        f"Tap here to see how you did.",
        f"https://wager.town/inbox",
    )


@shared_task
def score_game(game_id):
    game = models.Game.objects.get(id=game_id)
    try:
        game.score()
        logger.info("Finished scoring game with ID ->".format(game_id))
    except Exception:
        logger.info("Failed to score game with ID ->".format(game_id))
