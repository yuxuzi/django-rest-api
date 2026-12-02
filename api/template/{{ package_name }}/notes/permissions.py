from typing import Any

from rest_framework.permissions import BasePermission
from rest_framework.request import Request

from .models import Note


class IsOwner(BasePermission):
    """Allow an object only to the user who owns it."""

    def has_object_permission(self, request: Request, view: Any, obj: object) -> bool:
        return isinstance(obj, Note) and obj.owner_id == request.user.pk
