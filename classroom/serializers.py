from rest_framework import serializers
from .models import Classroom
from status.serializers import StatusSerializer

class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = '__all__'

class ClassroomListSerializer(serializers.ModelSerializer):
    status = StatusSerializer()

    class Meta:
        model = Classroom
        fields = ('classroom_id', 'room_number', 'slug', 'building', 'capacity', 'status')
