from rest_framework import viewsets
from django.db.models import Q

class TenantViewSetMixin:
    """
    Mixin to filter querysets by organization and handle global data.
    """
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # If the user is a global admin, they can see everything
        if getattr(self.request.user, 'is_staff', False):
            return queryset

        organization = getattr(self.request, 'organization', None)
        
        # Filter by organization OR global data
        if hasattr(queryset.model, 'organization'):
            if organization:
                return queryset.filter(Q(organization=organization) | Q(is_global=True))
            else:
                return queryset.filter(is_global=True)
        
        return queryset

    def perform_create(self, serializer):
        # Automatically assign organization on creation if not provided
        organization = getattr(self.request, 'organization', None)
        if organization and hasattr(serializer.Meta.model, 'organization'):
            serializer.save(organization=organization)
        else:
            serializer.save()
