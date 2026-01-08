from rest_framework import serializers
from .models import Teacher
# from departments.serializers import DepartmentListSerializer # Removed top-level import
from status.serializers import StatusSerializer
from routine.models import RoutineData


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class TeacherListSerializer(serializers.ModelSerializer):
    department = serializers.SerializerMethodField()
    status = StatusSerializer()
    availability = serializers.SerializerMethodField()

    class Meta:
        model = Teacher
        fields = ('first_name', 'last_name', 'code', 'slug', 'department', 'email', 'phone', 'hire_date', 'status', 'availability')

    def get_department(self, obj):
        from departments.serializers import DepartmentListSerializer # Local import
        return DepartmentListSerializer(obj.department).data
    
    def get_availability(self, obj):
        timeslot_id = self.context.get('timeslot')
        day_of_week = self.context.get('day_of_week')
        if not timeslot_id or not day_of_week:
            return "Not Applicable"
        
        is_busy = RoutineData.objects.filter(teacher=obj, time_slot_id=timeslot_id, day_of_week_id=day_of_week).exists()
        
        if is_busy:
            return "Unavailable"
        else:
            return "Available"
