from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrMechanic(BasePermission):
    """
    Custom permission to only allow admins or mechanics to edit objects.
    Read-only access is allowed for any authenticated user (e.g., clients).
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        # Allow read-only access for any authenticated user
        if request.method in SAFE_METHODS:
            return True

        # Write permissions are only allowed to admin and mechanic users.
        return request.user.profile.role in ('admin', 'mechanic')

class IsAdminUser(BasePermission):
    """
    Allows access only to admin users.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.profile.role == 'admin'
