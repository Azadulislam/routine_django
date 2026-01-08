from django.contrib import admin
from .models import Course, CourseTeacher

class CourseTeacherInline(admin.TabularInline):
    model = CourseTeacher
    extra = 1

class CourseAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'code', 'credit', 'credit_hours')
    search_fields = ('name', 'code')
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('credit',)
    inlines = [CourseTeacherInline]

admin.site.register(Course, CourseAdmin)
