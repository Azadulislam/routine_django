from django.utils.deprecation import MiddlewareMixin
from django.conf import settings
from .models import Organization

class OrganizationMiddleware(MiddlewareMixin):
    """
    Middleware to detect the current organization from the request.
    Priority:
    1. Header 'X-Organization-ID' (for API/Admin)
    2. User profile (if authenticated)
    """

    def process_request(self, request):
        request.organization = None
        
        # 1. Check header
        org_id = request.headers.get('X-Organization-ID')
        if org_id:
            try:
                request.organization = Organization.objects.get(organization_id=org_id)
                return
            except (Organization.DoesNotExist, ValueError):
                pass

        # 2. Check user profile
        if request.user.is_authenticated:
            try:
                if hasattr(request.user, 'profile') and request.user.profile.organization:
                    request.organization = request.user.profile.organization
            except Exception:
                pass
