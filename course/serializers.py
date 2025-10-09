from rest_framework import serializers
from .models import Course
from teacher_management.serializers import TeacherListSerializer
from routine.models import RoutineData

class CourseSerializer(serializers.ModelSerializer):
    teachers = TeacherListSerializer(many=True, read_only=True)
    status = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ('id', 'name', 'code', 'slug', 'credit', 'credit_hours', 'created_at', 'updated_at', 'teachers', 'status')

    def get_status(self, obj):
        timeslot_id = self.context.get('timeslot')
        day_of_week = self.context.get('day_of_week')
        if not timeslot_id:
            return "Not Applicable"

        # Get all teachers for the course
        course_teachers = obj.teachers.all()

        # Check if any of the teachers are already booked in the given timeslot
        for teacher in course_teachers:
            if RoutineData.objects.filter(teacher=teacher, time_slot_id=timeslot_id, day_of_week_id=day_of_week).exists():
                return "Unavailable"
        
        return "Available"
