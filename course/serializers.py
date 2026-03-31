from rest_framework import serializers
from .models import Course
from teacher_management.serializers import TeacherListSerializer
from routine.models import RoutineData

class CourseSerializer(serializers.ModelSerializer):
    teachers = serializers.SerializerMethodField()
    status = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ('id', 'name', 'code', 'slug', 'credit', 'credit_hours', 'created_at', 'updated_at', 'teachers', 'status')
        read_only_fields = ('slug',)

    def get_teachers(self, obj):
        teacher_serializer = TeacherListSerializer(
            obj.teachers.all(), 
            many=True, 
            context=self.context
        )
        return teacher_serializer.data

    def get_status(self, obj):
        timeslot_id = self.context.get('timeslot')
        day_of_week = self.context.get('day_of_week')
        if not timeslot_id:
            return "Not Applicable"
        
        # Check if the course is already scheduled for this timeslot
        # if RoutineData.objects.filter(time_slot_id=timeslot_id, day_of_week_id=day_of_week, course=obj.id).exists():
        #     return "Unavailable"

        course_teachers = obj.teachers.all()

        if not course_teachers.exists():
            return "Available"

        for teacher in course_teachers:
            # If we find at least one available teacher, the course is available.
            if not RoutineData.objects.filter(teacher=teacher, time_slot_id=timeslot_id, day_of_week_id=day_of_week).exists():
                return "Available"

        # If the loop completes without finding any available teacher, the course is unavailable.
        return "Unavailable"
