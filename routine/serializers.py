from batch_year.serializers import YearListSerializer
from course.models import Course
from course.serializers import CourseSerializer
from rest_framework import serializers
from .models import Routine, RoutineData
from semester.serializers import SemesterSerializer
from departments.serializers import DepartmentListSerializer
from batch.serializers import BatchSerializer
from status.serializers import StatusSerializer
from teacher_management.models import Teacher
from teacher_management.serializers import TeacherSerializer
from classroom.serializers import ClassroomListSerializer
from status.models import Status
from classroom.models import Classroom
from timeslot.models import TimeSlot

class CourseCodeSerializer(CourseSerializer):
    course_code = serializers.CharField(source='code')

    class Meta(CourseSerializer.Meta):
        fields = ('id', 'name', 'course_code', 'credit_hours', 'slug', 'credit', 'created_at', 'updated_at', 'teachers', 'status')

class TeacherCodeSerializer(TeacherSerializer):
    teacher_code = serializers.CharField(source='code')
    name = serializers.SerializerMethodField()

    class Meta(TeacherSerializer.Meta):
        fields = ('teacher_id', 'first_name', 'last_name', 'name', 'teacher_code', 'slug', 'status')

    def get_name(self, obj):
        return f"{obj.first_name} {obj.last_name or ''}".strip()

class RoutineDataSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer()
    routine = serializers.SlugRelatedField(
        queryset=Routine.objects.all(),
        slug_field='slug'
    )
    course = CourseSerializer()
    room = ClassroomListSerializer()
    status = StatusSerializer()
    class Meta:
        model = RoutineData
        fields = ('day_of_week', 'time_slot', 'course', 'teacher', 'routine', 'room', 'status')

class RoutineDataListSerializer(serializers.ModelSerializer):
    teacher = TeacherCodeSerializer()
    routine = serializers.SlugRelatedField(
        queryset=Routine.objects.all(),
        slug_field='slug'
    )
    status = StatusSerializer()
    course = CourseCodeSerializer()
    room = ClassroomListSerializer()
    class Meta:
        model = RoutineData
        fields = ('day_of_week', 'time_slot', 'course', 'teacher', 'routine', 'room', 'status')
        
class RoutineRoomDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoutineData
        fields = ('room', )

class RoutineSerializer(serializers.ModelSerializer):
    routine_data = RoutineDataSerializer(many=True, read_only=True)
    status = serializers.SlugRelatedField(
        queryset=Status.objects.all(),
        slug_field='slug'
    )

    class Meta:
        model = Routine
        fields = ('name', 'department', 'batch', 'year', 'semester', 'status', 'routine_year', 'routine_data', 'effective_from')

class RoutineListSerializer(serializers.ModelSerializer):
    department = DepartmentListSerializer()
    batch = BatchSerializer()
    year = YearListSerializer()
    semester = SemesterSerializer()
    status = StatusSerializer()
    routine_data = RoutineDataListSerializer(many=True, read_only=True)

    all_teachers = serializers.SerializerMethodField()
    all_courses = serializers.SerializerMethodField()

    class Meta:
        model = Routine
        fields = ('name', 'slug', 'department', 'batch', 'year', 'semester', 'status', 'routine_year', 'routine_data', 'created_at', 'updated_at', 'all_teachers', 'all_courses', 'effective_from')

    def get_all_teachers(self, obj):
        teachers = set()
        for rd in obj.routine_data.all():
            if rd.teacher:
                teachers.add(rd.teacher)
        return TeacherSerializer(list(teachers), many=True).data

    def get_all_courses(self, obj):
        courses = set()
        for rd in obj.routine_data.all():
            if rd.course:
                courses.add(rd.course)
        return CourseSerializer(list(courses), many=True).data


class SaveRoutineDataSerializer(serializers.ModelSerializer):
    teacher = serializers.SlugRelatedField(
        queryset=Teacher.objects.all(),
        slug_field='slug'
    )
    routine = serializers.SlugRelatedField(
        queryset=Routine.objects.all(),
        slug_field='slug'
    )
    course = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all()
    )

    class Meta:
        model = RoutineData
        fields = ('day_of_week', 'time_slot', 'course', 'teacher', 'routine')

class UpdateRoomSerializer(serializers.Serializer):
    day_of_week = serializers.IntegerField()
    time_slot = serializers.IntegerField()
    routine = serializers.SlugRelatedField(
        queryset=Routine.objects.all(),
        slug_field='slug'
    )
    room = serializers.PrimaryKeyRelatedField(queryset=Classroom.objects.all(), allow_null=True, required=False)
