from rest_framework.decorators import api_view
from rest_framework.response import Response
from classroom.models import Classroom
from status.models import Status
import json
import os
from django.conf import settings

@api_view(['GET'])
def get_status_data(request):
    try:
        with open(os.path.join(settings.DATA_CACHE_DIR, 'status.json'), 'r') as f:
            data = json.load(f)
        return Response(data)
    except FileNotFoundError:
        return Response({'error': 'Status data not found'}, status=404)

@api_view(['GET'])
def get_classrooms(request):
    classrooms = Classroom.objects.all()
    data = []
    for classroom in classrooms:
        data.append({
            'name': f'Room - {classroom.room_number}',
            'code': classroom.room_number,
            'id': classroom.id
        })
    return Response(data)