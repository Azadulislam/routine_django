from batch_year.serializers import YearListSerializer
from course.serializers import CourseSerializer
from rest_framework import serializers
from .models import Routine, RoutineData
from semester.serializers import SemesterSerializer
from departments.serializers import DepartmentListSerializer
from batch.serializers import BatchSerializer
from status.serializers import StatusSerializer
from teacher_management.models import Teacher

class RoutineDataSerializer(serializers.ModelSerializer):
    teacher = serializers.SlugRelatedField(
        queryset=Teacher.objects.all(),
        slug_field='slug'
    )
    routine = serializers.SlugRelatedField(
        queryset=Routine.objects.all(),
        slug_field='slug'
    )
    course = CourseSerializer()

    class Meta:
        model = RoutineData
        fields = ('day_of_week', 'time_slot', 'course', 'teacher', 'routine')
        
class RoutineRoomDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoutineData
        fields = ('room', )

class RoutineSerializer(serializers.ModelSerializer):
    routine_data = RoutineDataSerializer(many=True, read_only=True)

    class Meta:
        model = Routine
        fields = ('name', 'department', 'batch', 'year', 'semester', 'status', 'routine_data')

class RoutineListSerializer(serializers.ModelSerializer):
    department = DepartmentListSerializer()
    batch = BatchSerializer()
    year = YearListSerializer()
    semester = SemesterSerializer()
    status = StatusSerializer()
    routine_data = RoutineDataSerializer(many=True, read_only=True)

    class Meta:
        model = Routine
        fields = ('name', 'slug', 'department', 'batch', 'year', 'semester', 'status', 'routine_data', 'created_at', 'updated_at')
