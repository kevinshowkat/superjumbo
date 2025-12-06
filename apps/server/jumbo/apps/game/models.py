from django.db import models
from django.contrib.auth.models import User
from jsonfield import JSONField

from jumbo.apps.users.models import Group
from jumbo.apps.game.managers import PropManager
from jumbo.apps.game.props.prop_types import HARD_CODED_OUTCOME, OUTCOME_TYPES
from jumbo.apps.game.props.utils import get_prop_instance
from jumbo.apps.game.tasks import notify_game_scored


class Game(models.Model):
    """
    A game is essentially a collection of Props.

    A game is considered complete, when all of its props have been resolved.
    """

    WISDOM_OF_THE_CROWDS = "wis"
    COOPERATIVE_PLAY = "coop"
    GAME_TYPE_CHOICES = [
        (WISDOM_OF_THE_CROWDS, "Wisdom of the Crowds"),
        (COOPERATIVE_PLAY, "Cooperative Play"),
    ]

    FootballNfl = "🏈 NFL"
    FootballNcaa = "🏈 NCAA"
    BasketballNba = "🏀 NBA"
    BasketballNcaa = "🏀 NCAA"
    BaseballMlb = "⚾ MLB"
    BaseballNcaa = "⚾ NCAA"
    HockeyNhl = "🏒 NHL"
    HockeyNcaa = "🏒 NCAA"
    HorseRacing = "🐎 Horse Racing"
    Tennis = "🎾 Tennis"
    Boxing = "🥊 Boxing"
    Golf = "⛳ Golf"
    Soccer = "⚽ Soccer"
    SportsSims = "🎮 Sports Sims"
    AutoRacing = "🏎️ Auto Racing"
    Darts = "🎯 Darts"
    Cycling = "🚴 Cycling"
    WrestlingMma = "🤼 MMA"
    WrestlingWwe = "🤼 WWE"
    Lottery = "🎰 Lottery"
    Tv = "📺 TV Shows"
    Markets = "📈 Markets"
    Justforfun = "🤣 Just for Fun"
    

    THEME_CHOICES = [
        (FootballNfl, "🏈 NFL"),
        (FootballNcaa, "🏈 NCAA"),
        (BasketballNba, "🏀 NBA"),
        (BasketballNcaa, "🏀 NCAA"),
        (BaseballMlb, "⚾ MLB"),
        (BaseballNcaa, "⚾ NCAA"),
        (HockeyNhl, "🏒 NHL"),
        (HockeyNcaa, "🏒 NCAA"),
        (HorseRacing, "🐎 Horse Racing"),
        (Tennis, "🎾 Tennis"),
        (Boxing, "🥊 Boxing"),
        (Golf, "⛳ Golf"),
        (Soccer, "⚽ Soccer"),
        (SportsSims, "🎮 Sports Sims"),
        (AutoRacing, "🏎️ Auto Racing"),
        (Darts, "🎯 Darts"),
        (Cycling, "🚴 Cycling"),
        (WrestlingMma, "🤼 MMA"),
        (WrestlingWwe, "🤼 WWE"),
        (Lottery, "🎰 Lottery"),
        (Tv, "📺 TV Shows"),
        (Markets, "📈 Markets"),
        (Justforfun, "🤣 Just for Fun"),
    ]

    name = models.CharField(max_length=256)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    start_time = models.DateTimeField(null=True, blank=True)
    end_time = models.DateTimeField()
    latitude = models.DecimalField(
        max_digits=22, decimal_places=16, null=True, blank=True
    )
    longitude = models.DecimalField(
        max_digits=22, decimal_places=16, null=True, blank=True
    )
    thumbnail = models.URLField(null=True, blank=True)
    bar_owned = models.BooleanField(blank=True, default=False)
    code = models.CharField(max_length=32, null=True, blank=True)
    theme = models.CharField(
        max_length=32,
        choices=THEME_CHOICES,
        default=FootballNfl,
        null=True,
        blank=True,
    )
    game_type = models.CharField(
        max_length=4, choices=GAME_TYPE_CHOICES, default=WISDOM_OF_THE_CROWDS
    )
    prop_creators = models.ManyToManyField(
        User, related_name="prop_creator_for", blank=True
    ) 
    is_scored = models.BooleanField(default=False)
    prize = models.TextField(null=True, blank=True)
    alias = models.CharField(max_length=256, unique=True, null=True, blank=True)
    # If this is true, the winner of the game will have the total amount of 'points' (💸) wagered added to their account
    is_cash_prize = models.BooleanField(default=True)

    def requires_code(self) -> bool:
        """Whether the game requires a code to play."""
        return self.code is not None

    def verify_code(self, code):
        """Make sure that a given code matches the code for this game."""
        return code == self.code

    def score(self, force_reevaluate=False):
        """Score the game."""
        from .game_logic import get_game_score

        # First evaluate all of the props that are part of the game. Note that this
        # can throw. If that happens we'll propagate the exception.
        for prop in self.prop_set.all():
            if prop.result is None or force_reevaluate:
                prop.evaluate_prop()
            if prop.result is None:
                raise RuntimeError(f"Prop {prop.id} could not be evaluated")

        all_wagers = Wager.objects.select_related("group", "user").filter(
            prop__game=self
        )

        groups = set(x.group for x in all_wagers if x.group is not None)
        users = set(x.user for x in all_wagers if x.group is None)

        # Get rid of any previous scores
        GameScore.objects.filter(game=self).delete()

        game_scores_to_create = []
        all_users = []

        for group in groups:
            if group is None:
                continue
            score, details = get_game_score(self, group=group)
            game_scores_to_create.append(
                GameScore(group=group, game=self, score=score, details=details)
            )
            all_users += [x.user for x in group.users.all()]

        for user in users:
            score, details = get_game_score(self, user=user)

            game_scores_to_create.append(
                GameScore(user=user, game=self, score=score, details=details)
            )
            all_users.append(user)

        for user in all_users:
            notify_game_scored.delay(user.id, self.id)

        GameScore.objects.bulk_create(game_scores_to_create)

        self.is_scored = True
        self.save()

    def __str__(self):
        return self.name


class Prop(models.Model):
    """
    An prop represents something that happens in life. Bets can be placed on an prop.
    An prop is considered "resolved" if the prop is known and will not change in the future.
    Otherwise it is unresolved.
    """

    # The user that created this  prop.
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # The game this prop is attached to.
    game = models.ForeignKey(Game, on_delete=models.CASCADE)

    # Result is the final result of the prop. Once result is written, it should not change.
    result = models.BooleanField(blank=True, null=True)

    # Define the type of prop (used to select the appropriate PropClass)
    prop_type = models.CharField(
        max_length=3, choices=OUTCOME_TYPES, default=HARD_CODED_OUTCOME
    )

    # Configuration. Will be read by individual Prop subclasses to
    # handle prompting, possible values, and evaluation.
    config = JSONField()

    # Custom manager to make creation a bit easier.
    objects = PropManager()

    def get_prompt(self):
        """Gets a prompt for this prop."""
        try:
            return self._get_prop_instance().get_prompt()
        except:
            return "Error: Could not load prompt"

    def get_multiplier(self):
        """Calculate the multiplier for this prop."""
        from .game_logic import get_multiplier

        return get_multiplier(self)

    def get_evaluation_details(self):
        if self.result is None:
            return "Not yet evaluated"
        return self._get_prop_instance().get_evaluation_details()

    def evaluate_prop(self):
        """Checks to see if the prop has been resolved. If so, update the result."""
        result = self._get_prop_instance().evaluate()
        if result is not None:
            self.result = result
            self.save()

    def _get_prop_instance(self):
        """Get the prop instance for internal workings."""
        return get_prop_instance(self.config, self.prop_type)

    def __str__(self):
        return self.get_prompt()


class Wager(models.Model):
    """
    A user can place a wager on any given prop. Wagers are necessarily associated with the group
    the user was part of when the wager was created.
    """

    # The user who created the wager
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # The group the user was part of, at time of creation. Even if the user later leaves this group,
    # the wager is tied to the group (is this even right?)
    group = models.ForeignKey(Group, on_delete=models.CASCADE, null=True, blank=True)

    # The prop the wager is being placed on.
    prop = models.ForeignKey(Prop, on_delete=models.CASCADE)

    # The amount of the wager
    amount = models.IntegerField()

    # The users prediction for a given prop.
    prediction = models.BooleanField()

    # Wager timestamps are used for tie breaking.
    created = models.DateTimeField(auto_now_add=True)

    def is_correct(self) -> bool:
        """
        Whether the wager was correct. This should not be called before self.prop.resolved is True.
        """
        return self.prediction == self.prop.result

    def __str__(self):
        return f"Wager for {self.user} on prop {self.prop.pk}"


class GameScore(models.Model):
    """Once a game is scored the group is assigned a score."""

    game = models.ForeignKey(Game, on_delete=models.CASCADE)

    group = models.ForeignKey(Group, on_delete=models.CASCADE, null=True)

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    score = models.IntegerField()

    details = JSONField(null=True, blank=True)
