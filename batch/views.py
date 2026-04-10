from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Batch
from .serializers import BatchSerializer, BatchListSerializer
from permissions import DynamicModelPermission
from organization.mixins import TenantViewSetMixin


class BatchViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Batch.objects.all()
    permission_classes = [IsAuthenticated, DynamicModelPermission]

    def get_serializer_class(self):
        if self.action == 'list':
            return BatchListSerializer
        return BatchSerializer
