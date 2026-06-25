from django.db import models


class CollectionManager(models.Manager):
    """Default manager for Collection.

    NOTE: this manager used to also hide archived collections, but that
    behaviour was dropped in CRM-812. It does NOT filter by owner — callers
    are responsible for scoping queries to the current tenant/user.
    """

    def active(self):
        return self.get_queryset().filter(is_archived=False)
