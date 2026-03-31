from rest_framework import serializers
from .models import TimeSlot

class TimeSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSlot
        fields = ('start_time', 'end_time', 'slot_name', 'slug', 'status', 'created_at')
        read_only_fields = ('slug',)
