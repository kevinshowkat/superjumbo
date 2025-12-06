from datetime import timedelta
import pytz

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist

from jumbo.apps.game.models import Game, Prop
from jumbo.apps.game.generate_game import generate_prop, generate_nba_prop


class Command(BaseCommand):
    help = "Generates a new game based on upcoming events."

    def add_arguments(self, parser):
        parser.add_argument(
            "--require-weekday",
            action="store",
            help="Requires that the script is run on the given week day.",
        )

        parser.add_argument(
            "--game-type", action="store", help="What kind of game will be generated."
        )

        parser.add_argument(
            "--game-location", action="store", help="Where the game will be located."
        )

        parser.add_argument("--alias", action="store", help="Alias for the game.")

    def handle(self, *args, **options):
        currentTime = timezone.now()
        if (
            options.get("require_weekday", None) is not None
            and int(options["require_weekday"]) != currentTime.weekday()
        ):
            # This is needed since we only want to generate NFL games on Tuesday, and the heroku scheduler
            # has to run at least once a day.
            print("Not generating game as today is not the correct day of the week.")
            return

        game_type = options.get("game_type", "nfl")

        game_location = options.get("game_location", "default")

        bias_team = None

        if (
            game_type != "nba"
            and game_type != "nfl"
            and game_type != "nba_custom"
            and game_type != "basketball8_evergreen"
            and game_type != "basketball7_evergreen"
            and game_type != "basketball530_evergreen"
            and game_type != "baseball_evergreen"
            and game_type != "fin_evergreen"
            and game_type != "lotto_evergreen"
            and game_type != "stim_evergreen"
            and game_type != "social_evergreen"
        ):
            raise ValueError(f"Not sure how to generate a game for type {game_type}")

        start_time = currentTime.astimezone(pytz.timezone("US/Eastern"))
        start_time = start_time.replace(hour=9, minute=0, second=0, microsecond=0)
        user = User.objects.filter(username='superjumbo')[0]
        game_config = {"user": user, "start_time": start_time, "prize": "$10 USD"}

        NBA_CITY_CONFIGS = {
             "stock": {
                "lat": 40.69,
                "lng": -73.93,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/giphy%20-%202020-10-21T000338.474.gif?alt=media&token=a6dbbdc0-d30a-41c6-937f-22e4ad35190d",
                "city_name": "Crypto",
                "prize": "Points",
                "alias": "financial",
            },
             "lotto": {
                "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/giphy%20-%202020-10-22T000548.330.gif?alt=media&token=617f8c7e-6741-4502-b9c0-fd76530c9400",
                "city_name": "Lotto",
                "prize": "Points",
                "alias": "america",
            },
             "social": {
                "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/twitterrrrr.gif?alt=media&token=fd829e42-0406-4c24-8195-939cb164778d",
                "city_name": "Social",
                "prize": "Points",
                "alias": "social",
            },
            "stimulus": {
                "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/giphy%20(21).gif?alt=media&token=42647f4a-b00c-4023-aa26-d7ca56cc9cd2",
                "city_name": "Stimulus Freebie",
                "prize": "Points",
                "alias": "stimulus",
            },
            "houston": {
                "lat": 29.80,
                "lng": -98.33,
                "city_name": "Houston",
                "alias": "houston",
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/houston-blank.gif?alt=media&token=03517bf0-624d-4063-81ab-80479ac7fd1f",
                "prize": "Points",
            },
            "bo": {
                "lat": 42.36,
                "lng": -71.06,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/boston.gif?alt=media&token=6f8b3466-db4a-4569-8ba9-6b809c4dd670",
                "city_name": "Boston",
                "prize": "💰 Points Game",
                "bias_team": "2",
            },
            "portland": {
                "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/portland.gif?alt=media&token=042a4177-830c-43e9-9ea8-615c9d910757",
                "prize": "Points",
            },
            "philly": {
                "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/philly.gif?alt=media&token=42cc5976-2cf8-4fa8-aae5-8f45469b45d8",
                "prize": "Points",
            },
            "utah": {
                 "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/utah.gif?alt=media&token=1a9bad22-9a8a-4061-b602-e136913e9d98",
                "prize": "Points",
            },
            "nola": {
                "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/nola-master.gif?alt=media&token=71669ab4-e167-4353-bb91-9286b3700893",
                "prize": "Points",
            },
            "baseballs": {
                "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/mlb-baseballs.jpg?alt=media&token=3025f6b0-72b2-406d-ad5c-170b18a1931f",
                "prize": "Points",
            },
            "generic": {
                "lat": 29.80,
                "lng": -98.33,
                "thumbnail": "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/basketballs-generic.jpg?alt=media&token=2c222e34-b4f0-4d71-b28d-0337e94703bb",
                "prize": "Points",
            },
        }

        if game_type == "nba":
            end_time = start_time + timedelta(hours=11)
            game_config["end_time"] = end_time
            game_config[
                "thumbnail"
            ] = "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/giphy%20-%202020-02-05T155109.683.gif?alt=media&token=f8978662-a173-4608-8ada-9f39ef463767"
            game_config[
                "name"
            ] = f"Super Jumbo's NBA Daily Bonus Pick 'Em Game - {end_time.strftime('%m/%d')}"

        elif game_type == "nba_custom":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=11)
            game_config["end_time"] = end_time
            game_config["latitude"] = city_config["lat"]
            game_config["longitude"] = city_config["lng"]
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config["prize"] = city_config["prize"]
            game_config[
                "name"
            ] = f"{city_config['city_name']}'s Daily Game - {end_time.strftime('%m/%d')}"
            game_config["alias"] = (
                city_config["alias"]
                if "alias" in city_config
                else city_config["city_name"].replace(" ", "-").lower()
            )
            bias_team = city_config.get("bias_team", None)


        elif game_type == "basketball8_evergreen":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=12)
            game_config["end_time"] = end_time
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config['is_cash_prize'] = False
            game_config[
                "name"
            ] = f"{(end_time.strftime('%a, %b %d'))} - NBA Primetime Picks (Ends 8p CT)"
            game_config["alias"] = (
                "basketball8"
            )
            game_config["theme"] = (
                "🏀 Basketball"
            )

        elif game_type == "basketball7_evergreen":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=11)
            game_config["end_time"] = end_time
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config['is_cash_prize'] = False
            game_config[
                "name"
            ] = f"{(end_time.strftime('%a, %b %d'))} - NBA Primetime Picks (Ends 7p CT)"
            game_config["alias"] = (
                "basketball7"
            )
            game_config["theme"] = (
                "🏀 Basketball"
            )

        elif game_type == "basketball530_evergreen":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=9.5)
            game_config["end_time"] = end_time
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config['is_cash_prize'] = False
            game_config[
                "name"
            ] = f"{(end_time.strftime('%a, %b %d'))} - NBA Matchups"
            game_config["alias"] = (
                "basketball530"
            )
            game_config["theme"] = (
                "🏀 Basketball"
            )

        elif game_type == "baseball_evergreen":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=6)
            game_config["end_time"] = end_time
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config['is_cash_prize'] = False
            game_config[
                "name"
            ] = f"{(end_time.strftime('%a, %b %d'))} - MLB Team Picks"
            game_config["alias"] = (
                "baseball"
            )
            game_config["theme"] = (
                "⚾ Baseball"
            )


        elif game_type == "fin_evergreen":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=5)
            game_config["end_time"] = end_time
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config['is_cash_prize'] = False
            game_config[
                "name"
            ] = f"{(end_time.strftime('%a, %b %d'))} - Daily Markets Picks"
            game_config["alias"] = (
                "financial"
            )
            game_config["theme"] = (
                "📈 Markets"
            )


        elif game_type == "stim_evergreen":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=14)
            game_config["end_time"] = end_time
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config['is_cash_prize'] = False
            game_config[
                "name"
            ] = f"{end_time.strftime('%a, %b %d')} - Daily Tutorial Game"
            game_config["alias"] = (
                "lotto"
            )
            game_config["theme"] = (
                "📈 Markets"
            )



        elif game_type == "lotto_evergreen":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=11)
            game_config["end_time"] = end_time
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config['is_cash_prize'] = False
            game_config[
                "name"
            ] = f"{(end_time.strftime('%a, %b %d'))} - Daily Lotto Picks"
            game_config["alias"] = (
                "stimulus"
            )
            game_config["theme"] = (
                "🎰 Lottery"
            )


        elif game_type == "social_evergreen":
            city_config = NBA_CITY_CONFIGS[game_location]
            end_time = start_time + timedelta(hours=7)
            game_config["end_time"] = end_time
            game_config["thumbnail"] = city_config["thumbnail"]
            game_config["prize"] = city_config["prize"]
            game_config['is_cash_prize'] = False
            game_config[
                "name"
            ] = f"{(end_time.strftime('%a, %b %d'))} - Daily Social Media Props"
            game_config["alias"] = (
                "social"
            )
            game_config["theme"] = (
                "👾 Off-topic"
            )


        elif game_type == "nfl":
            # NFL games always end on Saturday
            days_delta = (5 - currentTime.weekday()) % 7
            end_time = start_time + timedelta(days_delta - 1, hours=15)
            game_config["end_time"] = end_time
            game_config[
                "thumbnail"
            ] = "https://firebasestorage.googleapis.com/v0/b/superjumbo-c413b.appspot.com/o/beat_the_computer_nfl.png?alt=media&token=0521c8e3-fa24-47fe-82e8-6db576af0436"  # Hardcoded
            game_config[
                "name"
            ] = f"NFL Weekly RoboProp - ending {end_time.strftime('%m/%d')}"

        alias = options.get("alias", None)
        if alias is not None:
            game_config["alias"] = alias

        # Alias is unique, so clear any games that already own that alias.
        alias = game_config.get("alias", None)
        if alias is not None:
            old_game = None
            try:
                old_game = Game.objects.get(alias=alias)
            except ObjectDoesNotExist:
                pass
            if old_game is not None:
                old_game.alias = None
                old_game.save()

        # Create the game
        game = Game.objects.create(**game_config)
        print(f"Created {game_config['name']}")

        # Add any hardcoded props
        # TODO: This should really have its own game type...


# SPORTS EVERGREENS

        if game_type == "basketball8_evergreen":
            hardcoded_prompts = [
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if game_type == "basketball7_evergreen":
            hardcoded_prompts = [
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if game_type == "basketball530_evergreen":
            hardcoded_prompts = [
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if game_type == "baseball_evergreen":
            hardcoded_prompts = [
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

## MARKET EVERGREEN



        if (game_type == "fin_evergreen"
            and currentTime.weekday() == 1): #Tuesday

            hardcoded_prompts =  [
                "Will the final digit of the Dow Jones at closing today be even?",
                "Will the final digit of the S&P500 at closing today be even?",
                "Will today's closing price of Facebook (FB) be higher than yesterday's?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "fin_evergreen"
            and currentTime.weekday() == 2): #Wednesday

            hardcoded_prompts =  [
                "Will the final digit of the Dow Jones at closing today be even?",
                "Will the final digit of the S&P500 at closing today be even?",
                "Will today's closing price of Google (GOOG) be higher than yesterday's?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "fin_evergreen"
            and currentTime.weekday() == 3): #Thursday

            hardcoded_prompts =  [
                "Will the final digit of the Dow Jones at closing today be even?",
                "Will the final digit of the S&P500 at closing today be even?",
                "Will today's closing price of Amazon (AMZN) be higher than yesterday's?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "fin_evergreen"
            and currentTime.weekday() == 4): #Friday

            hardcoded_prompts =  [
                "Will the final digit of the Dow Jones at closing today be even?",
                "Will the final digit of the S&P500 at closing today be even?",
                "Will today's closing price of Netflix (NFLX) be higher than yesterday's?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)
 



## LOTTO EVERGREEN


        if (game_type == "lotto_evergreen"
            and currentTime.weekday() == 0): #Monday

            hardcoded_prompts = [
                "Will the first number drawn in tonight's Ohio Pick 5 be even?",
                "Will the first number drawn in tonight's Lousiana Pick 3 be odd?",
                "Will the first number drawn in tonight's Florida Pick 5 be odd?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "lotto_evergreen"
            and currentTime.weekday() == 1): #Tuesday

            hardcoded_prompts = [
                "Will the gold Mega Ball drawn in tonight's Mega Millions be even?",
                "Will the first number drawn in tonight's Florida Pick 5 be even?",
                "Will the first number drawn in tonight's Lousiana Pick 3 be odd?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "lotto_evergreen"
            and currentTime.weekday() == 2): #Wednesday

            hardcoded_prompts = [
                "Will the red Poweball drawn in tonight's Powerball be even?",
                "Will the blue Star Ball drawn in tonight's Lotto America be even?",
                "Will the first number drawn in tonight's Florida Pick 5 be even?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "lotto_evergreen"
            and currentTime.weekday() == 3): #Thursday

            hardcoded_prompts = [
                "Will the first number drawn in tonight's Texas Cash 5 be even?",
                "Will the first number drawn in tonight's Florida Pick 5 be even?",
                "Will the first number drawn in tonight's Ohio Pick 5 be odd?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "lotto_evergreen"
            and currentTime.weekday() == 4): #Friday

            hardcoded_prompts = [
                "Will the gold Mega Ball drawn in tonight's Mega Millions be even?",
                "Will the first number drawn in tonight's Texas Cash 5 be even?",
                "Will the first number drawn in tonight's Lousiana Pick 3 be odd?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "lotto_evergreen"
            and currentTime.weekday() == 5): #Saturday

            hardcoded_prompts = [
                "Will the red Powerball drawn in tonight's Powerball be even?",
                "Will the blue Star Ball drawn in tonight's Lotto America be even?",
                "Will the first number drawn in tonight's Florida Pick 5 be even?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "lotto_evergreen"
            and currentTime.weekday() == 6): #Sunday

            hardcoded_prompts = [
                "Will the first number drawn in tonight's Florida Pick 5 be even?",
                "Will the first number drawn in tonight's Lousiana Pick 3 be even?",
                "Will the first number drawn in tonight's Ohio Pick 5 be even?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

## SOCIAL EVERGREEN


        if (game_type == "social_evergreen"
            and currentTime.weekday() == 0): #Monday

            hardcoded_prompts = [
                "Will Kevin Durant (@KDTrey5) tweet before 11:59PM EST tonight?",
                "Will Jose Canseco (@JoseCanseco) tweet before 11:59 EST tonight?",
                "Will Chad Johnson (@ochocinco) tweet before 11:59 EST tonight?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "social_evergreen"
            and currentTime.weekday() == 1): #Tuesday

            hardcoded_prompts = [
                "Will Kevin Durant (@KDTrey5) tweet before 11:59PM EST tonight?",
                "Will Jose Canseco (@JoseCanseco) tweet before 11:59 EST tonight?",
                "Will Chad Johnson (@ochocinco) tweet before 11:59 EST tonight?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "social_evergreen"
            and currentTime.weekday() == 2): #Wednesday

            hardcoded_prompts = [
                "Will Kevin Durant (@KDTrey5) tweet before 11:59PM EST tonight?",
                "Will Jose Canseco (@JoseCanseco) tweet before 11:59 EST tonight?",
                "Will Chad Johnson (@ochocinco) tweet before 11:59 EST tonight?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "social_evergreen"
            and currentTime.weekday() == 3): #Thursday

            hardcoded_prompts = [
                "Will Kevin Durant (@KDTrey5) tweet before 11:59PM EST tonight?",
                "Will Jose Canseco (@JoseCanseco) tweet before 11:59 EST tonight?",
                "Will Chad Johnson (@ochocinco) tweet before 11:59 EST tonight?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "social_evergreen"
            and currentTime.weekday() == 4): #Friday

            hardcoded_prompts = [
                "Will Kevin Durant (@KDTrey5) tweet before 11:59PM EST tonight?",
                "Will Jose Canseco (@JoseCanseco) tweet before 11:59 EST tonight?",
                "Will Chad Johnson (@ochocinco) tweet before 11:59 EST tonight?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "social_evergreen"
            and currentTime.weekday() == 5): #Saturday

            hardcoded_prompts = [
                "Will Kevin Durant (@KDTrey5) tweet before 11:59PM EST tonight?",
                "Will Jose Canseco (@JoseCanseco) tweet before 11:59 EST tonight?",
                "Will Chad Johnson (@ochocinco) tweet before 11:59 EST tonight?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        if (game_type == "social_evergreen"
            and currentTime.weekday() == 6): #Sunday

            hardcoded_prompts = [
                "Will Kevin Durant (@KDTrey5) tweet before 11:59PM EST tonight?",
                "Will Jose Canseco (@JoseCanseco) tweet before 11:59 EST tonight?",
                "Will Chad Johnson (@ochocinco) tweet before 11:59 EST tonight?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

## STIMULUS

        if game_type == "stim_evergreen":
            hardcoded_prompts = [
                "Great. Good luck this week -- and make sure to tell a friend!",
                "The top 12 players each week take home their entire balance in real cash. Got that?",
                "The goal is to grow your balance by betting on sports games daily. You like sports, right?",
                "Wager Town is a weekly fantasy sports competition. Wanna learn more?",
                "We heard that you like free cash. Is that true?",
            ]

            for prompt in hardcoded_prompts:
                Prop.objects.create_hardcoded(prompt=prompt, game=game, user=user)

        for _ in range(0):
            result = None
            if game_type == "nba" or game_type == "nba_custom" or game_type == "fin_evergreen" or game_type == "stim_evergreen" or game_type == "basketball530_evergreen" or game_type == "basketball7_evergreen" or game_type == "basketball8_evergreen" or game_type == "baseball_evergreen":
                result = generate_nba_prop(game, user, bias_team=bias_team)
            elif game_type == "nfl":
                result = generate_prop(game, user)

            if result is None:
                print("Could not generate a prop, cleaning up game")
                game.delete()
                return

        print("Generated all props")
