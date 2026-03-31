from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Status
from .serializers import StatusSerializer
from permissions import DynamicModelPermission

class StatusViewSet(viewsets.ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer
    permission_classes = [IsAuthenticated, DynamicModelPermission]

    def get_queryset(self):
        queryset = Status.objects.all()
        status_type = self.request.query_params.get('type')
        if status_type:
            queryset = queryset.filter(type=status_type)
        return queryset