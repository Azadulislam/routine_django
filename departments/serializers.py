from rest_framework import serializers
from .models import Department
from teacher_management.serializers import TeacherSerializer
from status.serializers import StatusSerializer
from status.models import Status

class DepartmentSerializer(serializers.ModelSerializer):
    status = serializers.SlugRelatedField(slug_field='title', queryset=Status.objects.filter(type='department'))

    class Meta:
        model = Department
        fields = '__all__'
        read_only_fields = ('slug',)

class DepartmentListSerializer(serializers.ModelSerializer):
    head_teacher = TeacherSerializer()
    status = StatusSerializer()

    class Meta:
        model = Department
        fields = ('department_id', 'department_name', 'slug', 'department_code', 'head_teacher', 'status', 'created_at')
