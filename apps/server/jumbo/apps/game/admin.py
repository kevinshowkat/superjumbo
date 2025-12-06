from django.contrib import admin
from jumbo.apps.game.models import Game, Prop, Wager


@admin.register(Game, Prop, Wager)
class GameAdmin(admin.ModelAdmin):
    pass
