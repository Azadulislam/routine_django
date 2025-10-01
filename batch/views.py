from rest_framework import viewsets
from .models import Batch
from .serializers import BatchSerializer, BatchListSerializer

class BatchViewSet(viewsets.ModelViewSet):
    queryset = Batch.objects.all()

    def get_serializer_class(self):
        if self.action == 'list':
            return BatchListSerializer
        return BatchSerializer
