from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Group(models.Model):
    """Groups can have any number of users, but a user can only be part of one group at a time."""

    SCORING_AVERAGE = "avg"
    SCORING_MEDIAN = "med"
    SCORING_RANDOM = "rnd"
    SCORING_CHOICES = [
        (SCORING_AVERAGE, "Average"),
        (SCORING_MEDIAN, "Median"),
        (SCORING_RANDOM, "Random"),
    ]

    ALPHA_PUNISH = "pun"
    ALPHA_REWARD = "rew"
    ALPHA_CHOICES = [(ALPHA_PUNISH, "Punish"), (ALPHA_REWARD, "Reward")]

    REWARD_EQUAL = "eq"
    REWARD_PROPORTIONAL = "prp"

    REWARD_CHOICES = [(REWARD_EQUAL, "Equal"), (REWARD_PROPORTIONAL, "Proportional")]

    name = models.CharField(max_length=256)
    # The user who created this group, allowed extra permissions.
    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    scoring = models.CharField(
        max_length=3, choices=SCORING_CHOICES, default=SCORING_AVERAGE
    )
    alpha = models.CharField(max_length=3, choices=ALPHA_CHOICES, default=ALPHA_REWARD)
    rewards = models.CharField(
        max_length=3, choices=REWARD_CHOICES, default=REWARD_EQUAL
    )
    latitude = models.DecimalField(
        max_digits=22, decimal_places=16, null=True, blank=True
    )
    longitude = models.DecimalField(
        max_digits=22, decimal_places=16, null=True, blank=True
    )
    thumbnail = models.URLField(null=True, blank=True)
    private = models.BooleanField(blank=True, default=False)

    def __str__(self):
        return self.name


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    group = models.ForeignKey(
        Group, on_delete=models.SET_NULL, null=True, related_name="users", blank=True
    )
    paypal_username = models.CharField(max_length=256, null=True, blank=True)
    referred_by = models.CharField(max_length=256, null=True, blank=True)
    is_baller = models.BooleanField(default=False)
    is_subscriber = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username


class Referral(models.Model):
    referred_by = models.CharField(max_length=256, null=True, blank=True)
    referred_user = models.CharField(max_length=256, null=True, blank=True)
    referral_time = models.DateTimeField(auto_now_add=True)


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=Profile)
def create_referral(sender, instance, created, **kwargs):
    if not instance.referred_by is None:
        # TODO: Add referred_by user validation.
        previous_referral = Referral.objects.filter(referred_user=instance.user.username)
        if previous_referral.count() == 0:
            Referral.objects.create(referred_by=instance.referred_by,
                                    referred_user=instance.user.username)
