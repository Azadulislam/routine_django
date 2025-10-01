from rest_framework import serializers
from .models import Teacher
# from departments.serializers import DepartmentListSerializer # Removed top-level import
from status.serializers import StatusSerializer

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class TeacherListSerializer(serializers.ModelSerializer):
    department = serializers.SerializerMethodField()
    status = StatusSerializer()

    class Meta:
        model = Teacher
        fields = ('first_name', 'last_name', 'code', 'slug', 'department', 'email', 'phone', 'hire_date', 'status')

    def get_department(self, obj):
        from departments.serializers import DepartmentListSerializer # Local import
        return DepartmentListSerializer(obj.department).data
