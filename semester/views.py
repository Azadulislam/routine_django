from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Semester
from .serializers import SemesterSerializer
from permissions import DynamicModelPermission

class SemesterViewSet(viewsets.ModelViewSet):
    queryset = Semester.objects.all()
    serializer_class = SemesterSerializer
    permission_classes = [IsAuthenticated, DynamicModelPermission]