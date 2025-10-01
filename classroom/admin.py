from django.contrib import admin
from .models import Classroom

class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'building', 'capacity', 'status', 'slug')
    search_fields = ('room_number', 'building')
    prepopulated_fields = {'slug': ('building', 'room_number')}

admin.site.register(Classroom, ClassroomAdmin)