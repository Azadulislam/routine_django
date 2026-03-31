from rest_framework import serializers
from .models import Classroom
from status.serializers import StatusSerializer
from routine.models import RoutineData

class ClassroomSerializer(serializers.ModelSerializer):
    status_availability = serializers.SerializerMethodField()

    class Meta:
        model = Classroom
        fields = ('classroom_id', 'room_number', 'slug', 'building', 'capacity', 'status', 'status_availability')
        read_only_fields = ('slug',)

    def get_status_availability(self, obj):
        timeslot_id = self.context.get('timeslot')
        day_of_week = self.context.get('day_of_week')
        if not timeslot_id or not day_of_week:
            return "Available"
        
        # Check if the classroom is already scheduled for this timeslot in any non-archived routine
        is_occupied = RoutineData.objects.filter(
            time_slot_id=timeslot_id, 
            day_of_week_id=day_of_week, 
            room=obj
        ).exclude(routine__status__slug='archived-routine').exists()

        return "Unavailable" if is_occupied else "Available"

class ClassroomListSerializer(serializers.ModelSerializer):
    status = StatusSerializer()
    status_availability = serializers.SerializerMethodField()

    class Meta:
        model = Classroom
        fields = ('classroom_id', 'room_number', 'slug', 'building', 'capacity', 'status', 'status_availability')
        read_only_fields = ('slug',)

    def get_status_availability(self, obj):
        timeslot_id = self.context.get('timeslot')
        day_of_week = self.context.get('day_of_week')
        if not timeslot_id or not day_of_week:
            return "Available"
        
        # Check if the classroom is already scheduled for this timeslot in any non-archived routine
        is_occupied = RoutineData.objects.filter(
            time_slot_id=timeslot_id, 
            day_of_week_id=day_of_week, 
            room=obj
        ).exclude(routine__status__slug='archived-routine').exists()

        return "Unavailable" if is_occupied else "Available"
