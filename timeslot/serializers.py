from rest_framework import serializers
from .models import TimeSlot

class TimeSlotSerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(source='organization.name', read_only=True)

    class Meta:
        model = TimeSlot
        fields = ('id', 'start_time', 'end_time', 'slot_name', 'slug', 'status', 'created_at', 'is_global', 'organization', 'organization_name')
        read_only_fields = ('slug',)

    def to_internal_value(self, data):
        if 'start_time' in data and 'end_time' in data and 'slot_name' not in data:
            data['slot_name'] = f"{data['start_time']} - {data['end_time']}"
        return super().to_internal_value(data)
