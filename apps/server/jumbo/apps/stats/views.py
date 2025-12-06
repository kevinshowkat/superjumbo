from django.contrib.auth.models import User
from rest_framework import viewsets
from rest_framework.response import Response

from jumbo.apps.users.models import Group
from .stats import evaluate_stat


class StatsViewSet(viewsets.ViewSet):
    """Viewset for requesting stats about various jumbo entities."""

    def create(self, request):
        requested_stats = request.data.get("stats", [])
        results = []
        for stat in requested_stats:
            result = stat.copy()
            try:
                result["value"] = evaluate_stat(stat)
            except Exception as e:
                result["error"] = str(e)
            results.append(result)

        return Response({"stats": results}, status=200)
