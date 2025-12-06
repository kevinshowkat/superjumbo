from rest_framework import serializers

from jumbo.apps.game.models import Game, Prop, Wager, GameScore

from jumbo.apps.users.serializers import (
    GroupSerializer,
    SimpleUserSerializer,
    UserSerializer,
)

from jumbo.apps.game.props.utils import get_prop_instance
from jumbo.apps.game.game_logic import get_max_prop_wager_amount


class GameScoreSerializer(serializers.ModelSerializer):
    group = GroupSerializer()
    user = UserSerializer()

    class Meta:
        model = GameScore
        fields = ("id", "group", "user", "game", "score")


class GameScoreSerializerShort(serializers.ModelSerializer):
    class Meta:
        model = GameScore
        fields = ("id", "score")


class GameScoreSerializerWithDetails(serializers.ModelSerializer):
    group = GroupSerializer()
    user = UserSerializer()

    class Meta:
        model = GameScore
        fields = ("id", "group", "user", "game", "score", "details")


class SummarizedGameScoreSerializer(serializers.Serializer):
    """Serialize a collection of game scores that have been summed for a user."""

    user = UserSerializer()
    score = serializers.IntegerField()


class LeaderboardSerializer(serializers.Serializer):
    """Summarize the leaderboards."""

    leaderboard = SummarizedGameScoreSerializer(many=True)


class MultiplierListSerializer(serializers.Serializer):
    """Serilize a collection of prop multipliers."""
    multipliers = serializers.ListField(child=serializers.FloatField())


class PropSerializer(serializers.ModelSerializer):
    prompt = serializers.CharField(source="get_prompt", read_only=True)
    evaluation_details = serializers.CharField(
        source="get_evaluation_details", read_only=True
    )
    multiplier = serializers.FloatField(source="get_multiplier", read_only=True)
    user = UserSerializer(read_only=True)

    def validate(self, data):
        """Make sure that the configuration can be properly parsed."""
        if "config" in data:
            try:
                get_prop_instance(data["config"], data["prop_type"])
            except Exception:
                raise serializers.ValidationError("Could not parse prop configuration")
        return data

    class Meta:
        model = Prop
        fields = (
            "id",
            "result",
            "prompt",
            "config",
            "game",
            "user",
            "prop_type",
            "evaluation_details",
            "multiplier",
        )
        read_only_fields = ("id", "user", "prompt")


class WagerSerializer(serializers.ModelSerializer):
    def validate(self, data):
        user = self.context["request"].user
        prop = data["prop"] if "prop" in data else self.instance.prop
        if data["amount"] > get_max_prop_wager_amount(prop, user):
            raise serializers.ValidationError("This wager is too large.")
        # TODO: This may want a unique together user + prop constraint? Something to think about...
        return data

    class Meta:
        model = Wager
        fields = ("id", "prop", "prediction", "amount", "user")
        read_only_fields = ("id", "user")


class GameSerializer(serializers.ModelSerializer):
    props = PropSerializer(many=True, source="prop_set", read_only=True)
    game_scores = GameScoreSerializer(many=True, source="gamescore_set", read_only=True)
    requires_code = serializers.BooleanField(read_only=True)
    user = SimpleUserSerializer(read_only=True)

    class Meta:
        model = Game
        fields = (
            "id",
            "name",
            "props",
            "game_scores",
            "latitude",
            "longitude",
            "start_time",
            "end_time",
            "thumbnail",
            "user",
            "bar_owned",
            "requires_code",
            "code",
            "game_type",
            "prop_creators",
            "is_scored",
            "prize",
            "alias",
            "theme",
        )

        read_only_fields = ("id", "user", "alias")


class GameSerializerShort(serializers.ModelSerializer):
    """A serializer that gets less information about each game to support faster lookups."""

    game_scores = GameScoreSerializerShort(
        many=True, source="gamescore_set", read_only=True
    )
    user = SimpleUserSerializer(read_only=True)

    class Meta:
        model = Game
        fields = (
            "id",
            "name",
            "latitude",
            "longitude",
            "thumbnail",
            "prize",
            "is_scored",
            "game_type",
            "bar_owned",
            "end_time",
            "theme",
            "game_scores",
            "user",
        )
