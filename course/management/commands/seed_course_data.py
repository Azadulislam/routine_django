from django.core.management.base import BaseCommand
from departments.models import Department
from teacher_management.models import Teacher
from status.models import Status
from batch.models import Batch
from batch_year.models import BatchYear
from semester.models import Semester
from course.models import Course, CourseTeacher

class Command(BaseCommand):
    help = 'Seeds the database with initial data for courses, teachers, etc.'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Create Status objects
        status_active, _ = Status.objects.get_or_create(title='Active', type='course')
        status_inactive, _ = Status.objects.get_or_create(title='Inactive', type='course')
        self.stdout.write(self.style.SUCCESS('Successfully created Status objects.'))

        # Create Department objects
        dept_cse, created = Department.objects.get_or_create(department_code='CSE', defaults={'department_name': 'Computer Science and Engineering'})
        if not created and dept_cse.department_name != 'Computer Science and Engineering':
            dept_cse.department_name = 'Computer Science and Engineering'
            dept_cse.save()

        dept_eee, created = Department.objects.get_or_create(department_code='EEE', defaults={'department_name': 'Electrical and Electronic Engineering'})
        if not created and dept_eee.department_name != 'Electrical and Electronic Engineering':
            dept_eee.department_name = 'Electrical and Electronic Engineering'
            dept_eee.save()
        self.stdout.write(self.style.SUCCESS('Successfully created Department objects.'))

        # Create Teacher objects
        teacher1, _ = Teacher.objects.update_or_create(
            email='john.doe@example.com',
            defaults={
                'first_name': 'John',
                'last_name': 'Doe',
                'code': 'JD01',
                'phone': '1234567890',
                'department': dept_cse,
                'status': status_active
            }
        )
        teacher2, _ = Teacher.objects.update_or_create(
            email='jane.smith@example.com',
            defaults={
                'first_name': 'Jane',
                'last_name': 'Smith',
                'code': 'JS01',
                'phone': '0987654321',
                'department': dept_eee,
                'status': status_active
            }
        )
        self.stdout.write(self.style.SUCCESS('Successfully created Teacher objects.'))

        # Create Batch, BatchYear, Semester objects
        batch_2020, _ = Batch.objects.get_or_create(batch_name='2020', defaults={'start_year': 2020, 'end_year': 2024, 'department': dept_cse, 'status': status_active})
        batch_year_1, _ = BatchYear.objects.get_or_create(title='1st Year', defaults={'code': '1Y'})
        semester_1, _ = Semester.objects.get_or_create(title='1st Semester')
        self.stdout.write(self.style.SUCCESS('Successfully created Batch, BatchYear, and Semester objects.'))

        # Create Course objects
        course1, _ = Course.objects.get_or_create(
            name='Introduction to Programming',
            code='CSE101',
            credit=3.0,
            department=dept_cse,
            batch=batch_2020,
            year=batch_year_1,
            semester=semester_1
        )
        course2, _ = Course.objects.get_or_create(
            name='Digital Logic Design',
            code='CSE102',
            credit=3.0,
            department=dept_cse,
            batch=batch_2020,
            year=batch_year_1,
            semester=semester_1
        )
        self.stdout.write(self.style.SUCCESS('Successfully created Course objects.'))

        # Create CourseTeacher associations
        CourseTeacher.objects.get_or_create(course=course1, teacher=teacher1)
        CourseTeacher.objects.get_or_create(course=course2, teacher=teacher1)
        CourseTeacher.objects.get_or_create(course=course2, teacher=teacher2)
        self.stdout.write(self.style.SUCCESS('Successfully created CourseTeacher associations.'))

        self.stdout.write(self.style.SUCCESS('Data seeding complete.'))