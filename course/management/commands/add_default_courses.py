from django.core.management.base import BaseCommand
from course.models import Course, CourseTeacher
from teacher_management.models import Teacher
from departments.models import Department
from batch.models import Batch
from batch_year.models import BatchYear
from semester.models import Semester
from django.utils.text import slugify
import random

class Command(BaseCommand):
    help = 'Adds default course data from data.txt and assigns a random teacher.'

    def handle(self, *args, **kwargs):
        self.stdout.write("Adding default course data...")

        teachers = list(Teacher.objects.all())
        
        # Fetch default department, batch, year, and semester
        try:
            default_department = Department.objects.first()
            default_batch = Batch.objects.first()
            default_year = BatchYear.objects.first()
            default_semester = Semester.objects.first()

            if not all([default_department, default_batch, default_year, default_semester]):
                self.stdout.write(self.style.ERROR("Please ensure at least one Department, Batch, BatchYear, and Semester exist in the database."))
                return
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error fetching default related objects: {e}"))
            return

        course_data = [
            {'code': 'CSE 3100', 'title': 'Web Based Application Lab/Project', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'CSE 3101', 'title': 'Database Systems', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'CSE 3102', 'title': 'Database Systems Sessional', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'CSE 3103', 'title': 'Data Communication', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'CSE 3104', 'title': 'Data Communication Sessional', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'CSE 3105', 'title': 'Microprocessors and Assembly Language', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'CSE 3106', 'title': 'Microprocessors and Assembly Language Sessional', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'CSE 3108', 'title': 'Technical Writing and Presentation Sessional', 'credit': 2.0, 'credit_hours': 2.0},
            {'code': 'CSE 3201', 'title': 'Operating Systems', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'CSE 3202', 'title': 'Operating Systems Sessional', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'CSE 3301', 'title': 'Software Engineering', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'EEE 3101', 'title': 'Electrical Circuits', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'EEE 3102', 'title': 'Electrical Circuits Lab', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'EEE 3103', 'title': 'Electronics I', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'EEE 3104', 'title': 'Electronics I Lab', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'EEE 3201', 'title': 'Power Systems', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'EEE 3202', 'title': 'Power Systems Lab', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'EEE 3301', 'title': 'Digital Signal Processing', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'BBA 3101', 'title': 'Principles of Management', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'BBA 3102', 'title': 'Financial Accounting', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'BBA 3103', 'title': 'Business Communication', 'credit': 2.0, 'credit_hours': 2.0},
            {'code': 'BBA 3201', 'title': 'Marketing Management', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'BBA 3202', 'title': 'Business Statistics', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'BBA 3301', 'title': 'Human Resource Management', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'CIV 3101', 'title': 'Structural Analysis', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'CIV 3102', 'title': 'Structural Analysis Lab', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'CIV 3103', 'title': 'Geotechnical Engineering', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'CIV 3104', 'title': 'Geotechnical Engineering Lab', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'CIV 3201', 'title': 'Fluid Mechanics', 'credit': 3.0, 'credit_hours': 3.0},
            {'code': 'CIV 3202', 'title': 'Fluid Mechanics Lab', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'Math 3101', 'title': 'Mathematics-V', 'credit': 1.0, 'credit_hours': 1.0},
            {'code': 'Hum 3101', 'title': 'Industrial Law and Safety Management', 'credit': 1.0, 'credit_hours': 1.0}
        ]

        for data in course_data:
            try:
                code = data['code']
                title = data['title']
                credit = data['credit']
                credit_hours = data['credit_hours']
                
                course, created = Course.objects.get_or_create(
                    code=code,
                    defaults={
                        'name': title,
                        'credit': credit,
                        'credit_hours': credit_hours,
                        'slug': slugify(title),
                        'department': default_department,
                        'batch': default_batch,
                        'year': default_year,
                        'semester': default_semester,
                    }
                )

                if created:
                    self.stdout.write(self.style.SUCCESS(f'Successfully added course: {course.code} - {course.name}'))
                    if teachers:
                        teacher = random.choice(teachers)
                        CourseTeacher.objects.create(course=course, teacher=teacher)
                        self.stdout.write(self.style.SUCCESS(f'  - Assigned teacher: {teacher}'))
                else:
                    self.stdout.write(self.style.WARNING(f'Course {course.code} - {course.name} already exists.'))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error adding course {data.get('code', '')}: {e}"))

        self.stdout.write("Default course data addition complete.")
