from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from django.db.models import Q

class TenantViewSetMixin:
    """
    Mixin to filter querysets by organization and handle global data.
    """
    def get_queryset(self):
        queryset = super().get_queryset()
        organization = getattr(self.request, 'organization', None)

        if not hasattr(queryset.model, 'organization'):
            return queryset.filter(is_global=True)

        # Staff with no org header = see everything; staff with org header = scoped to that org
        if getattr(self.request.user, 'is_staff', False) and not organization:
            return queryset

        scope = self.request.query_params.get('scope')
        if scope == 'own':
            return queryset.filter(organization=organization, is_global=False)
        if scope == 'global':
            return queryset.filter(is_global=True)
        if scope == 'all' and not getattr(self.request.user, 'is_staff', False):
            # Non-staff cannot use scope=all, fall back to org+global
            scope = None

        if organization:
            return queryset.filter(Q(organization=organization) | Q(is_global=True))

        return queryset.filter(is_global=True)

    def perform_create(self, serializer):
        if (
            hasattr(serializer.Meta.model, 'is_global')
            and 'is_global' in serializer.validated_data
            and not getattr(self.request.user, 'is_superuser', False)
        ):
            raise PermissionDenied("Only superusers can manage global data.")
        organization = getattr(self.request, 'organization', None)
        if organization and hasattr(serializer.Meta.model, 'organization'):
            serializer.save(organization=organization, is_global=False)
        else:
            serializer.save()

    def perform_update(self, serializer):
        if (
            hasattr(serializer.Meta.model, 'is_global')
            and 'is_global' in serializer.validated_data
            and not getattr(self.request.user, 'is_superuser', False)
        ):
            raise PermissionDenied("Only superusers can manage global data.")
        serializer.save()


