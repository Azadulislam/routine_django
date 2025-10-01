from django.contrib import admin
from .models import Teacher
from course.models import CourseTeacher

class CourseTeacherInline(admin.TabularInline):
    model = CourseTeacher
    extra = 1

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'code', 'email', 'phone', 'department', 'status', 'hire_date')
    prepopulated_fields = {'slug': ('first_name', 'last_name')}
    list_filter = ('department', 'status', 'hire_date')
    search_fields = ('first_name', 'last_name', 'email', 'phone', 'code')
    inlines = [CourseTeacherInline]
