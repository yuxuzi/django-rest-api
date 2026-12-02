from rest_framework import serializers

from .models import Note


class NoteSerializer(serializers.ModelSerializer):  # type: ignore[type-arg]
    """Public fields of a note. The owner is set by the server, never by the client."""

    class Meta:
        model = Note
        fields = ("id", "title", "body", "created_at")
        read_only_fields = ("id", "created_at")
