from rest_framework.permissions import BasePermission
from django.contrib.auth.models import Permission
from django.apps import apps


class DynamicModelPermission(BasePermission):
    """
    Dynamic permission class that checks Django Permission model.

    Automatically detects app_label and model_name from ViewSet's queryset.
    Checks if user has the required permission based on HTTP method:
    - GET: view_{model_name}
    - POST: add_{model_name}
    - PUT/PATCH: change_{model_name}
    - DELETE: delete_{model_name}

    Superusers bypass all permission checks.
    Non-superusers without permissions will be denied.
    """

    def get_required_permission(self, method, model_name):
        """
        Map HTTP method to Django permission codename.
        """
        if method == 'GET':
            return f'view_{model_name}'
        elif method == 'POST':
            return f'add_{model_name}'
        elif method in ['PUT', 'PATCH']:
            return f'change_{model_name}'
        elif method == 'DELETE':
            return f'delete_{model_name}'
        return None

    def has_permission(self, request, view):
        """
        Check if user has permission for the request.
        Superusers always have permission.
        """
        # Superusers bypass all permission checks
        if request.user and request.user.is_superuser:
            return True

        # Anonymous users not allowed
        if not request.user or not request.user.is_authenticated:
            return False

        # Get model info from viewset
        if not hasattr(view, 'queryset') or not view.queryset:
            # If no queryset, allow authenticated users
            return True

        try:
            model = view.queryset.model
            app_label = model._meta.app_label
            model_name = model._meta.model_name
        except (AttributeError, ValueError):
            # If can't get model info, allow authenticated users
            return True

        # Get required permission codename
        permission_codename = self.get_required_permission(request.method, model_name)

        if not permission_codename:
            # If no permission mapping, allow authenticated users
            return True

        # Build full permission string: app_label.codename
        full_permission = f'{app_label}.{permission_codename}'

        # Check if user has the permission
        return request.user.has_perm(full_permission)
