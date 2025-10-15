from departments.models import Department
from django.db import models
from django.utils.text import slugify

# Import foreign key models
from days.models import Day
from batch.models import Batch # Assuming Batch model exists in batch app
from batch_year.models import BatchYear
from semester.models import Semester
from course.models import Course # Assuming Course model exists in coures app
from teacher_management.models import Teacher # Assuming Teacher model exists in teacher_management app
from classroom.models import Classroom # Assuming Classroom model exists in classroom app
from timeslot.models import TimeSlot
from status.models import Status


class Routine(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(max_length=255, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='routines')
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE, related_name='routines')
    year = models.ForeignKey(BatchYear, on_delete=models.CASCADE, related_name='routines')
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name='routines')
    status = models.ForeignKey(Status, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'type': 'routine'})
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['batch', 'semester', 'year']
        unique_together = ('batch', 'semester', 'year') # A batch can only have one routine per day per semester
        verbose_name = "Routine"
        verbose_name_plural = "Routines"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
            try:
                self.status = Status.objects.get(type='routine', slug='draft')
            except Status.DoesNotExist:
                self.status = None
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - {self.batch} - {self.semester} - {self.year}"


class RoutineData(models.Model):
    id = models.AutoField(primary_key=True)
    routine = models.ForeignKey(Routine, on_delete=models.CASCADE, related_name='routine_data')
    day_of_week = models.ForeignKey(Day, on_delete=models.CASCADE, related_name='routines')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='routine_entries')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='routine_entries')
    room = models.ForeignKey(Classroom, on_delete=models.SET_NULL, null=True, blank=True, related_name='routine_entries')
    time_slot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE, related_name='routine_entries')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'routine_data'
        ordering = ['routine', 'time_slot']
        unique_together = ('routine', 'day_of_week', 'time_slot', 'room') # A room can only be used once per day and time slot within a routine
        verbose_name = "Routine Data"
        verbose_name_plural = "Routine Data"

    def __str__(self):
        return f"{self.routine.name} - {self.time_slot} - {self.course}"
