from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class CollectionListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Scoped to the authenticated user via the reverse relation.
        collections = request.user.collections.filter(is_archived=False)
        return Response([{"id": c.id, "name": c.name} for c in collections])
