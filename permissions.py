from rest_framework.permissions import BasePermission


class DynamicModelPermission(BasePermission):
    """
    2-layer permission check:

    Layer 1 — OrganizationModelAccess:
        Is this model enabled for the current organization?
        No record → allowed by default (open).

    Layer 2 — Django Group permissions (existing behavior):
        Does the user have the required Django permission for this HTTP method?
        Superusers bypass both layers.
    """

    METHOD_ACTION_MAP = {
        'GET':    'view',
        'POST':   'add',
        'PUT':    'change',
        'PATCH':  'change',
        'DELETE': 'delete',
    }

    def _get_model_info(self, view):
        """Extract (app_label, model_name) from the ViewSet queryset."""
        try:
            model = view.queryset.model
            return model._meta.app_label, model._meta.model_name
        except AttributeError:
            return None, None

    def _layer1_org_access(self, organization, app_label, model_name):
        """
        Check Layer 1: is this model enabled for the organization?
        Returns True if no rule exists (default open) or rule says enabled.
        """
        if organization is None:
            return True
        from organization.models import OrganizationModelAccess
        from django.contrib.contenttypes.models import ContentType
        try:
            ct = ContentType.objects.get_by_natural_key(app_label, model_name)
            rule = OrganizationModelAccess.objects.get(
                organization=organization,
                content_type=ct,
            )
            return rule.is_enabled
        except (OrganizationModelAccess.DoesNotExist, ContentType.DoesNotExist):
            return True  # No rule → allow by default

    def _layer2_group_permission(self, request, app_label, model_name):
        """
        Check Layer 2: does the user have the required Django permission?
        Checks both direct user permissions and org-scoped Membership groups.
        Falls back to standard user.has_perm if no Membership exists.
        """
        action = self.METHOD_ACTION_MAP.get(request.method)
        if not action:
            return True

        codename = f'{action}_{model_name}'
        full_perm = f'{app_label}.{codename}'

        organization = getattr(request, 'organization', None)

        # Check org-scoped Membership groups first
        if organization is not None:
            from organization.models import Membership
            from django.contrib.auth.models import Permission
            from django.contrib.contenttypes.models import ContentType

            org_group_ids = Membership.objects.filter(
                user=request.user,
                organization=organization,
            ).values_list('group_id', flat=True)

            if org_group_ids.exists():
                has_via_membership = Permission.objects.filter(
                    group__id__in=org_group_ids,
                    content_type__app_label=app_label,
                    codename=codename,
                ).exists()
                return has_via_membership

        # Fallback: standard Django permission check (direct + global groups)
        return request.user.has_perm(full_perm)

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        # Superusers bypass everything
        if request.user.is_superuser:
            return True

        app_label, model_name = self._get_model_info(view)
        if not app_label:
            return True  # No model info → allow authenticated users

        organization = getattr(request, 'organization', None)

        # Staff without org header see everything (existing behavior)
        if request.user.is_staff and organization is None:
            return True

        # Layer 1: org-level model access
        if not self._layer1_org_access(organization, app_label, model_name):
            return False

        # Layer 2: role/group permission
        return self._layer2_group_permission(request, app_label, model_name)
