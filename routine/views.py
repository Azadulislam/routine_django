from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from teacher_management.models import Teacher
from .models import Routine, RoutineData
from .serializers import RoutineRoomDataSerializer, SaveRoutineDataSerializer
from .serializers import RoutineSerializer, RoutineListSerializer, RoutineDataSerializer # Import RoutineListSerializer

class RoutineViewSet(viewsets.ModelViewSet):
    queryset = Routine.objects.all()
    lookup_field = 'slug'

    def get_serializer_class(self):
        if self.action == 'list' or self.action == 'retrieve':
            return RoutineListSerializer
        return RoutineSerializer

    @action(detail=False, methods=['get'])
    def check_name_uniqueness(self, request):
        name = request.query_params.get('name', None)
        if name is None:
            return Response({'error': 'Name parameter is required.'}, status=400)

        is_unique = not Routine.objects.filter(name__iexact=name).exists()
        return Response({'is_unique': is_unique})


class RoutineDataViewSet(viewsets.ModelViewSet):
    queryset = RoutineData.objects.all()

    def get_serializer_class(self):
        if self.action == 'list' or self.action == 'retrieve':
            return RoutineDataSerializer
        return SaveRoutineDataSerializer
    
    @action(detail=False, methods=['post'])
    def save_room(self, request):
        serializer = RoutineRoomDataSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
