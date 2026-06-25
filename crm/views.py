import logging

from django.db import transaction
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from . import enrichment
from .cache import summary_cache
from .models import AccessLog, Collection
from .serializers import CollectionSummarySerializer

logger = logging.getLogger(__name__)


class CollectionListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Scoped to the authenticated user via the reverse relation.
        collections = request.user.collections.filter(is_archived=False)
        return Response([{"id": c.id, "name": c.name} for c in collections])


class CollectionSummaryView(APIView):
    """GET /api/collections/summary/ — engagement summary per collection."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        cached = summary_cache.get("summary")
        if cached is not None:
            return Response(cached)

        collections = (
            Collection.objects
            .active()
            .select_related("owner")
        )

        self._record_access(request.user)

        data = CollectionSummarySerializer(collections, many=True).data
        summary_cache.set("summary", data)
        return Response(data)

    def _record_access(self, user):
        with transaction.atomic():
            log, created = AccessLog.objects.get_or_create(user=user)
            log.hits += 1
            log.save()
            if created:
                enrichment.touch_remote(user.id)
