from rest_framework import serializers
from .models import BatchYear

class BatchYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatchYear
        fields = '__all__'

class YearListSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatchYear
        fields = ('title', 'slug', 'code', 'created_at')

