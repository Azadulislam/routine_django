from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import BatchYear
from .serializers import BatchYearSerializer
from permissions import DynamicModelPermission
from organization.mixins import TenantViewSetMixin

class BatchYearViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = BatchYear.objects.all()
    serializer_class = BatchYearSerializer
    permission_classes = [IsAuthenticated, DynamicModelPermission]