from rest_framework import viewsets
from .models import Classroom
from .serializers import ClassroomSerializer, ClassroomListSerializer

class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.all()

    def get_serializer_class(self):
        if self.action == 'list':
            return ClassroomListSerializer
        return ClassroomSerializer
