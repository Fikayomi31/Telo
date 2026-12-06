from rest_framework.permissions import BasePermission


class IsTailor(BasePermission):

    message = "Only registered tailors can access this endpoint."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == request.user.Role.TAILOR
        )