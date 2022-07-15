from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    message = 'Изменение и удаление чужого контента запрещено!'

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return request.method in permissions.SAFE_METHODS or (
            obj.author == request.user
        )


class isAuthenticated(permissions.BasePermission):

    def has_permission(self, request, view):
        return request.user.is_authenticated
