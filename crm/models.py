from django.conf import settings
from django.db import models

from .managers import CollectionManager


class Collection(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="collections",
    )
    name = models.CharField(max_length=200)
    is_archived = models.BooleanField(default=False)
    credits_spent = models.IntegerField(default=0)
    # Internal margin figure — must never be exposed through the public API.
    internal_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = CollectionManager()

    def __str__(self):
        return self.name


class Company(models.Model):
    collection = models.ForeignKey(
        Collection,
        on_delete=models.CASCADE,
        related_name="companies",
    )
    name = models.CharField(max_length=200)
    # Nullable: companies imported before the status rollout have NULL here.
    status = models.CharField(max_length=20, null=True, blank=True)
    replied = models.BooleanField(default=False)
    opened = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class AccessLog(models.Model):
    """Per-user access counter (reserved for analytics)."""

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    hits = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)
