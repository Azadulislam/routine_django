from rest_framework import serializers
from .models import TimeSlot

class TimeSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSlot
        fields = ('id', 'start_time', 'end_time', 'slot_name', 'slug', 'status', 'created_at')
        read_only_fields = ('slug',)

    def to_internal_value(self, data):
        if 'start_time' in data and 'end_time' in data and 'slot_name' not in data:
            data['slot_name'] = f"{data['start_time']} - {data['end_time']}"
        return super().to_internal_value(data)
