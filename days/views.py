from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Day
from .serializers import DaySerializer
from permissions import DynamicModelPermission
from organization.mixins import TenantViewSetMixin

class DayViewSet(TenantViewSetMixin, viewsets.ModelViewSet):
    queryset = Day.objects.all()
    serializer_class = DaySerializer
    permission_classes = [IsAuthenticated, DynamicModelPermission]