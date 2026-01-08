from django.contrib import admin
from .models import Semester

@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ('semester_id', 'title', 'code', 'slug')
    prepopulated_fields = {'slug': ('code', 'title')}
