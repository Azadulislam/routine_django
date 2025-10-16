from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from teacher_management.models import Teacher
from classroom.models import Classroom
from departments.models import Department
from .models import Routine, RoutineData
from .serializers import RoutineRoomDataSerializer, SaveRoutineDataSerializer, UpdateRoomSerializer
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
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            # Check if routine data already exists
            try:
                existing = RoutineData.objects.get(
                    day_of_week=serializer.validated_data['day_of_week'],
                    time_slot=serializer.validated_data['time_slot'],
                    routine=serializer.validated_data['routine']
                )
                # Update existing record
                for attr, value in serializer.validated_data.items():
                    setattr(existing, attr, value)
                existing.save()
                return Response(self.get_serializer(existing).data, status=200)
            except RoutineData.DoesNotExist:
                # Create new record
                self.perform_create(serializer)
                return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    @action(detail=False, methods=['post'])
    def save_room(self, request):
        serializer = RoutineRoomDataSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    @action(detail=False, methods=['put'])
    def update_room(self, request):
        serializer = UpdateRoomSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)
        
        validated_data = serializer.validated_data
        room = validated_data.get('room')
        
        # Validate room exists
        if room and not Classroom.objects.filter(classroom_id=room).exists():
            return Response({'error': 'Room not found'}, status=404)
        
        try:
            routine_data = RoutineData.objects.get(
                day_of_week=validated_data['day_of_week'],
                time_slot=validated_data['time_slot'],
                routine=validated_data['routine']
            )
            # Check if room is already occupied for this routine, day, and time slot (matches DB constraint)
            if room and RoutineData.objects.filter(
                routine=validated_data['routine'],
                day_of_week=validated_data['day_of_week'],
                time_slot=validated_data['time_slot'],
                room_id=room
            ).exclude(id=routine_data.id).exists():
                return Response({'error': 'Room is already occupied for this day and time slot'}, status=400)
            
            routine_data.room_id = room
            routine_data.save()
            return Response({'message': 'Room updated successfully'}, status=200)
        except RoutineData.DoesNotExist:
            return Response({'error': 'Routine data not found'}, status=404)
    
    @action(detail=False, methods=['delete'])
    def delete_slot(self, request):
        day_of_week = request.data.get('day_of_week')
        time_slot = request.data.get('time_slot')
        routine_slug = request.data.get('routine')
        
        try:
            routine_data = RoutineData.objects.get(
                day_of_week=day_of_week,
                time_slot=time_slot,
                routine__slug=routine_slug
            )
            routine_data.delete()
            return Response({'message': 'Routine data deleted successfully'}, status=204)
        except RoutineData.DoesNotExist:
            return Response({'error': 'Routine data not found'}, status=404)
    
    @action(detail=False, methods=['get'])
    def filtered(self, request):
        teacher = request.query_params.get('teacher')
        department = request.query_params.get('department')
        classroom = request.query_params.get('classroom')
        
        queryset = RoutineData.objects.all()
        
        if teacher:
            queryset = queryset.filter(teacher__slug=teacher)
        elif department:
            queryset = queryset.filter(routine__department__slug=department)
        elif classroom:
            queryset = queryset.filter(room__slug=classroom)
        else:
            return Response([], status=200)
        
        serializer = RoutineDataSerializer(queryset, many=True)
        return Response(serializer.data)
