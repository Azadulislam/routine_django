from rest_framework import viewsets
from .models import Teacher
from .serializers import TeacherSerializer, TeacherListSerializer

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    
    def get_serializer_class(self):
        if self.action == 'list' or self.action == 'retrieve':
            return TeacherListSerializer
        return TeacherSerializer