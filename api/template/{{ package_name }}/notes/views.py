from __future__ import annotations

from django.db.models import QuerySet
from rest_framework import serializers, viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Note
from .permissions import IsOwner
from .serializers import NoteSerializer


class NoteViewSet(viewsets.ModelViewSet):  # type: ignore[type-arg]
    """Create, read, update, and delete the caller's own notes.

    Another user's note is not found, rather than forbidden, so ids cannot be probed.
    """

    serializer_class = NoteSerializer
    permission_classes = (IsAuthenticated, IsOwner)

    def get_queryset(self) -> QuerySet[Note]:
        if getattr(self, "swagger_fake_view", False):  # schema generation has no user
            return Note.objects.none()
        return Note.objects.filter(owner_id=self.request.user.pk)

    def perform_create(self, serializer: serializers.BaseSerializer[Note]) -> None:
        serializer.save(owner=self.request.user)
