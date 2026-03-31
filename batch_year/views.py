from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import BatchYear
from .serializers import BatchYearSerializer
from permissions import DynamicModelPermission

class BatchYearViewSet(viewsets.ModelViewSet):
    queryset = BatchYear.objects.all()
    serializer_class = BatchYearSerializer
    permission_classes = [IsAuthenticated, DynamicModelPermission]