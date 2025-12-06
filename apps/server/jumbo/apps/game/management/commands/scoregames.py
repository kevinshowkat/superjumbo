from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from jumbo.apps.game.models import Game


class Command(BaseCommand):
    help = "Scores any games that have ended."

    def handle(self, *args, **options):
        ended_games = Game.objects.filter(end_time__lt=timezone.now())
        for game in ended_games:
            if game.is_scored:
                continue
            print(f"Scoring {game}")
            try:
                game.score()
            except Exception as e:
                print(f"Encountered exception scoring {game}", e)
