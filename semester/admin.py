from django.contrib import admin
from .models import Semester

@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}
