from rest_framework import serializers
from .models import Batch
from departments.serializers import DepartmentSerializer
from teacher_management.serializers import TeacherSerializer
from status.serializers import StatusSerializer

class BatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Batch
        fields = '__all__'
        read_only_fields = ('slug',)

class BatchListSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer()
    advisor = TeacherSerializer()
    status = StatusSerializer()

    class Meta:
        model = Batch
        fields = ('batch_id', 'batch_name', 'slug', 'department', 'start_year', 'end_year', 'advisor', 'status')
