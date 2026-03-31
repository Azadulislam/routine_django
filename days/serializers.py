from rest_framework import serializers
from .models import Day
from status.models import Status

class DaySerializer(serializers.ModelSerializer):
    status = serializers.SlugRelatedField(slug_field='title', queryset=Status.objects.filter(type='day'))

    class Meta:
        model = Day
        fields = ('id', 'name', 'slug', 'order', 'status', 'created_at')
        read_only_fields = ('slug',)
