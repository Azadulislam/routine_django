from rest_framework import serializers
from .models import Status

class StatusSerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(source='organization.name', read_only=True)

    class Meta:
        model = Status
        fields = ('id', 'title', 'slug', 'type', 'description', 'is_global', 'organization', 'organization_name')
        read_only_fields = ('slug',)
