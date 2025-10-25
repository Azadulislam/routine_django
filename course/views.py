from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Course
from .serializers import CourseSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    @action(detail=False, methods=['post'])
    def get_courses_for_routine(self, request):
        department = request.data.get('department', None)
        batch = request.data.get('batch', None)
        year = request.data.get('year', None)
        semester = request.data.get('semester', None)
        timeslot_id = request.data.get('timeslot', None) # Added timeslot_id

        if department is None or batch is None or year is None or semester is None:
            return Response({'error': 'Department, batch, year, and semester parameters are required.'}, status=status.HTTP_400_BAD_REQUEST)

        courses = Course.objects.filter(
            department__slug__iexact=department, 
            batch__slug__iexact=batch, 
            year__slug__iexact=year, 
            semester__slug__iexact=semester
        )
        
        # Pass timeslot_id to the serializer context
        serializer = CourseSerializer(courses, many=True, context={'timeslot': timeslot_id, 'day_of_week': request.data.get('day_of_week', None)})
        return Response(serializer.data)
