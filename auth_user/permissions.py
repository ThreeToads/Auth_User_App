from rest_framework import permissions


class IsAdminRole(permissions.BasePermission):
    """
    Разрешает доступ только пользователям с ролью 'admin'.
    """

    def has_permission(self, request, view):
        return (
                request.user.is_authenticated and
                request.user.roles.filter(role__name='admin').exists()
        )
