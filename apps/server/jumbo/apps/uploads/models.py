from django.db import models


class Upload(models.Model):
    """A very simple class for handling user uploads."""

    data = models.FileField()
