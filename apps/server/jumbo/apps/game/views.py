import dateutil.parser
from django.contrib.auth.models import User
from django.db.models import Sum, Q
from pytz import timezone
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.metadata import BaseMetadata
from rest_framework.response import Response

from jumbo.apps.game.serializers import (
    GameSerializer,
    GameSerializerShort,
    PropSerializer,
    WagerSerializer,
    GameScoreSerializerWithDetails,
    LeaderboardSerializer,
)
from jumbo.apps.game.models import Game, Prop, Wager, GameScore
from jumbo.apps.game.permissions import (
    IsOwnerOrReadOnly,
    IsGameOwnerOrReadOnly,
    IsPropCreator,
    IsReadOnly,
)
from jumbo.apps.game.props.structured.options import get_structured_prop_options
from jumbo.apps.game.generate_game import generate_prop
from jumbo.apps.game.game_logic import get_max_prop_wager_amount
from jumbo.apps.game.tasks import score_game


class StructuredPropMetadata(BaseMetadata):
    """
    Include all possible options for sturctured props.
    """

    def determine_metadata(self, request, view):
        return get_structured_prop_options()


class GameShortViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = GameSerializerShort
    filterset_fields = {"end_time": ["lt", "gt", "isnull"]}

    def get_queryset(self):
        if (
            self.request.user.is_authenticated
            and "my_games" in self.request.query_params
        ):
            # Show the user games that they played in and all games that
            # haven't been scored yet.
            return Game.objects.filter(Q(gamescore__user=self.request.user))

        if (
            self.request.user.is_authenticated
            and "admin_games" in self.request.query_params
        ):
            # Only show SJ games

            return Game.objects.filter(
                Q(user=2) | Q(user=5) | Q(user=126) | Q(user=2055)
            )

        if (
            self.request.user.is_authenticated
            and "nonscored_games" in self.request.query_params
        ):
            # Show the user games that they played in and all games that
            # haven't been scored yet.
            return Game.objects.filter(Q(is_scored=False))

        return Game.objects.all()


class GameViewSet(viewsets.ModelViewSet):
    queryset = Game.objects.all()
    serializer_class = GameSerializer
    permission_classes = [IsOwnerOrReadOnly]
    filterset_fields = {"end_time": ["lt", "gt", "isnull"], "alias": ["exact"]}

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[])
    def check_code(self, request, pk=None):
        game = self.get_object()
        if game.verify_code(request.data.get("code", None)):
            return Response(status=204)
        else:
            return Response({"code": "Incorrect code"}, status=400)

    @action(detail=True, methods=["post"])
    def generate_prop(self, request, pk=None):
        game = self.get_object()
        user = request.user
        generate_prop(game, user)
        return Response(status=201)

    @action(detail=True, methods=["post"])
    def score(self, request, pk=None):
        game = self.get_object()
        score_game.delay(game.id)
        return Response(status=status.HTTP_204_NO_CONTENT)


class PropViewSet(viewsets.ModelViewSet):
    serializer_class = PropSerializer
    permission_classes = [IsGameOwnerOrReadOnly, IsPropCreator]
    filterset_fields = {"game__end_time": ["lt", "gt", "isnull"], "prop_type": ["exact"]}

    def get_queryset(self):
        start_date = self.request.query_params.get("end_time__gt", None)
        end_date = self.request.query_params.get("end_time__lt", None)
        queryset = Prop.objects.all()
        if start_date is not None:
            try:
                start_date = dateutil.parser.parse(start_date)
            except ValueError:
                return Response(
                    {"error": f"Could not prase date {start_date}"}, status=400
                )
            if start_date.tzinfo == None:
                start_date = timezone("America/New_York").localize(start_date)
            # Grab only the games that ended after our start date.
            queryset = queryset.filter(game__end_time__gte=start_date)
        if end_date is not None:
            try:
                end_date = dateutil.parser.parse(end_date)
            except ValueError:
                return Response(
                    {"error": f"Could not prase date {end_date}"}, status=400
                )
            if end_date.tzinfo == None:
                end_date = timezone("America/New_York").localize(end_date)
            # Grab only the games that ended after our start date.
            queryset = queryset.filter(game__end_time__lte=end_date)
        return queryset


    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=["post"], metadata_class=StructuredPropMetadata)
    def create_structured(self, request, pk=None):
        pass

    @action(detail=True, methods=["post"])
    def evaluate(self, request, pk=None):
        prop = self.get_object()
        prop.evaluate_prop()
        return Response(self.get_serializer(prop).data, status=200)

    @action(detail=True, methods=["get"])
    def max_wager(self, request, pk=None):
        if not request.user.is_authenticated:
            return Response({"max_amount": 0}, status=200)
        prop = self.get_object()
        return Response(
            {"max_amount": get_max_prop_wager_amount(prop, request.user)}, status=200
        )


class WagerViewSet(viewsets.ModelViewSet):
    queryset = Wager.objects.all()
    serializer_class = WagerSerializer
    permission_classes = [IsOwnerOrReadOnly]
    filterset_fields = ("user", "prop__game", "created")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, group=self.request.user.profile.group)


class GameScoreViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = GameScore.objects.all()
    serializer_class = GameScoreSerializerWithDetails
    permission_classes = [IsReadOnly]

    @action(detail=False, methods=["get"])
    def leaderboard(self, request):
        """
        Gets the current weekly leaderboard.
        This only looks at GameScores that have a User component
        so will not count any groups that you participated in.
        """
        start_date = request.query_params.get("start_date", None)
        end_date = request.query_params.get("end_date", None)
        theme = request.query_params.get("theme", None)

        queryset = GameScore.objects.filter(
            user__isnull=False,
            # , game__user__is_superuser=True
        )

        if theme is not None:
            queryset = queryset.filter(game__theme=theme)

        if start_date is not None:
            try:
                start_date = dateutil.parser.parse(start_date)
            except ValueError:
                return Response(
                    {"error": f"Could not prase date {start_date}"}, status=400
                )
            if start_date.tzinfo == None:
                start_date = timezone("America/New_York").localize(start_date)
            # Grab only the games that ended after our start date.
            queryset = queryset.filter(game__end_time__gte=start_date)

        if end_date is not None:
            try:
                end_date = dateutil.parser.parse(end_date)
            except ValueError:
                return Response(
                    {"error": f"Could not prase date {end_date}"}, status=400
                )
            if end_date.tzinfo == None:
                end_date = timezone("America/New_York").localize(end_date)
            # Grab only the games that ended after our start date.
            queryset = queryset.filter(game__end_time__lte=end_date)

        # Values lets us query over the aggergation by user. We then
        # annotate the sum of the scores and order by that sum.
        top_users = (
            queryset.values("user").annotate(sum_score=Sum("score")).order_by("-sum_score")
        )[:50]

        # Add referral bonuses to game scores
        leaderboard = []
        for data in top_users:
            score = data["sum_score"]
            leaderboard.append({
                "user": User.objects.get(id=data["user"]),
                "score": score,
            })
        leaderboard = sorted(leaderboard, key=lambda d: -d["score"])

        # Load into a serializer so we can get proper rendering. Right now
        # this requires loading the database models from the database which
        # could potentially be batched/optimized.
        serializer = LeaderboardSerializer(
            instance={
                "leaderboard": leaderboard
            }
        )
        return Response(serializer.data, status=200)