from django.db import models
from django.contrib.auth.models import User


class CheckoutSession(models.Model):
    session_id = models.CharField(max_length=512)
    user = models.ForeignKey(User, on_delete=models.CASCADE)


class Subscription(models.Model):
    stripe_id = models.CharField(max_length=64)
    status = models.CharField(max_length=64, default="incomplete")
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
