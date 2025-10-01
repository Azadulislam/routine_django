from rest_framework import viewsets
from .models import BatchYear
from .serializers import BatchYearSerializer

class BatchYearViewSet(viewsets.ModelViewSet):
    queryset = BatchYear.objects.all()
    serializer_class = BatchYearSerializer