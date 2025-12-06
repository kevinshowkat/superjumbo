from rest_framework import viewsets, serializers
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from jumbo.apps.uploads.models import Upload


class UploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Upload
        fields = ("data",)


class UploadViewSet(viewsets.ModelViewSet):
    """Viewset for interacting with push notifications."""

    permission_classes = [IsAuthenticated]
    serializer_class = UploadSerializer
    queryset = Upload.objects.all()
