from typing import Any


from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from teacher_management.models import Teacher
from classroom.models import Classroom
from departments.models import Department
from .models import Routine, RoutineData
from .serializers import RoutineRoomDataSerializer, SaveRoutineDataSerializer, UpdateRoomSerializer
from .serializers import RoutineSerializer, RoutineListSerializer, RoutineDataSerializer # Import RoutineListSerializer
from status.models import Status
from timeslot.models import TimeSlot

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
            course = serializer.validated_data.get('course')
            if course and course.credit_hours > 1:
                # This is a multi-period course, check for conflicts
                all_slots = list(TimeSlot.objects.order_by('start_time'))
                current_slot = serializer.validated_data['time_slot']
                
                try:
                    current_slot_index = all_slots.index(current_slot)
                except ValueError:
                    return Response({'error': 'Current time slot not found in ordered list.'}, status=400)

                additional_slots_needed = int(course.credit_hours) - 1
                slots_to_check = 0
                next_slot_index = current_slot_index + 1
                
                checked_slots = []

                while slots_to_check < additional_slots_needed and next_slot_index < len(all_slots):
                    next_slot = all_slots[next_slot_index]
                    next_slot_index += 1

                    if 'break-time_slot' in next_slot.status.slug:
                        continue

                    checked_slots.append(next_slot)
                    slots_to_check += 1

                if len(checked_slots) < additional_slots_needed:
                    return Response({'error': 'Not enough time slots available in the day for this course.'}, status=400)

                for slot_to_check in checked_slots:
                    if RoutineData.objects.filter(
                        day_of_week=serializer.validated_data['day_of_week'],
                        time_slot=slot_to_check,
                        routine=serializer.validated_data['routine']
                    ).exists():
                        return Response({'error': 'slots is not avialable for this course'}, status=400)


            try:
                existing = RoutineData.objects.get(
                    day_of_week=serializer.validated_data['day_of_week'],
                    time_slot=serializer.validated_data['time_slot'],
                    routine=serializer.validated_data['routine']
                )
                # Before updating, if the course is changing, delete the old hidden slots
                if existing.course != serializer.validated_data.get('course'):
                    self.delete_hidden_slots(existing)

                # Update existing record
                for attr, value in serializer.validated_data.items():
                    setattr(existing, attr, value)
                existing.save()
                # After saving, we can check for course credit hours and create hidden slots
                self.create_hidden_slots(existing)
                return Response(self.get_serializer(existing).data, status=200)
            except RoutineData.DoesNotExist:
                # Create new record
                new_instance = serializer.save()
                # After creating, we can check for course credit hours and create hidden slots
                self.create_hidden_slots(new_instance)
                return Response(self.get_serializer(new_instance).data, status=201)
        return Response(serializer.errors, status=400)

    def _iterate_hidden_slots(self, routine_data_instance):
        if not routine_data_instance.course or routine_data_instance.course.credit_hours <= 1:
            return

        try:
            hidden_status = Status.objects.get(slug='hidden-routine_data')
        except Status.DoesNotExist:
            return

        all_slots = list(TimeSlot.objects.order_by('start_time'))
        try:
            current_slot_index = all_slots.index(routine_data_instance.time_slot)
        except ValueError:
            return

        additional_slots = int(routine_data_instance.course.credit_hours) - 1
        processed_count = 0
        next_slot_index = current_slot_index + 1

        while processed_count < additional_slots and next_slot_index < len(all_slots):
            next_slot = all_slots[next_slot_index]
            if 'break-time_slot' not in next_slot.status.slug:
                yield next_slot, hidden_status
                processed_count += 1
            next_slot_index += 1

    def create_hidden_slots(self, routine_data_instance):
        for next_slot, hidden_status in self._iterate_hidden_slots(routine_data_instance):
            RoutineData.objects.create(
                routine=routine_data_instance.routine,
                day_of_week=routine_data_instance.day_of_week,
                course=routine_data_instance.course,
                teacher=routine_data_instance.teacher,
                room=routine_data_instance.room,
                time_slot=next_slot,
                status=hidden_status
            )

    def delete_hidden_slots(self, routine_data_instance):
        for next_slot, hidden_status in self._iterate_hidden_slots(routine_data_instance):
            try:
                hidden_slot = RoutineData.objects.get(
                    routine=routine_data_instance.routine,
                    day_of_week=routine_data_instance.day_of_week,
                    course=routine_data_instance.course,
                    time_slot=next_slot,
                    status=hidden_status
                )
                hidden_slot.delete()
            except RoutineData.DoesNotExist:
                pass  # Slot might not exist, which is fine

    def update_hidden_slots_room(self, routine_data_instance, new_room):
        for next_slot, hidden_status in self._iterate_hidden_slots(routine_data_instance):
            try:
                hidden_slot = RoutineData.objects.get(
                    routine=routine_data_instance.routine,
                    day_of_week=routine_data_instance.day_of_week,
                    course=routine_data_instance.course,
                    time_slot=next_slot,
                    status=hidden_status
                )
                hidden_slot.room = new_room
                hidden_slot.save()
            except RoutineData.DoesNotExist:
                pass
    
    @action(detail=False, methods=['put'])
    def update_room(self, request):
        serializer = UpdateRoomSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)
        
        validated_data = serializer.validated_data
        room = validated_data.get('room')
        
        # Validate room exists
        if room and not Classroom.objects.filter(classroom_id=room.classroom_id).exists():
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
                room=room
            ).exclude(id=routine_data.id).exists():
                return Response({'error': 'Room is already occupied for this day and time slot'}, status=400)
            
            routine_data.room = room
            routine_data.save()

            # If this is a main slot, update its hidden slots' room
            if routine_data.status.slug != 'hidden-routine_data':
                self.update_hidden_slots_room(routine_data, room)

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
            
            # If this is a main slot, delete its hidden slots
            if routine_data.status.slug != 'hidden-routine_data':
                self.delete_hidden_slots(routine_data)

            routine_data.delete()
            return Response({'message': 'Routine data deleted successfully'}, status=204)
        except RoutineData.DoesNotExist:
            return Response({'error': 'Routine data not found'}, status=404)
    
    @action(detail=False, methods=['get'])
    def filtered(self, request):
        teacher = request.query_params.get('teacher')
        department = request.query_params.get('department')
        classroom = request.query_params.get('classroom')
        
        # Start with a base queryset that only includes published routines
        queryset = RoutineData.objects.filter(routine__status__slug='published-routine')
        if teacher:
            queryset = queryset.filter(teacher__slug=teacher)
        elif department:
            queryset = queryset.filter(routine__department__slug=department)
        elif classroom:
            queryset = queryset.filter(room__slug=classroom)
        else:
            return Response([], status=200)
        
        # Add select_related to optimize queries
        queryset = queryset.select_related(
            'teacher',
            'routine',
            'course',
            'room',
            'routine__status',
            'routine__department'
        )
        
        serializer = RoutineDataSerializer(queryset, many=True)
        return Response(serializer.data)
