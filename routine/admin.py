from django.contrib import admin
from .models import Routine, RoutineData

class RoutineDataInline(admin.TabularInline):
    model = RoutineData
    extra = 1 # Number of empty forms to display
    fields = ('day_of_week', 'course', 'teacher', 'room', 'time_slot')
    raw_id_fields = ('course', 'teacher', 'room', 'time_slot') # For better performance with many related objects

@admin.register(Routine)
class RoutineAdmin(admin.ModelAdmin):
    list_display = ('name', 'batch', 'semester_id', 'status', 'created_at', 'updated_at')
    list_filter = ('status', 'batch', 'semester_id')
    search_fields = ('name', 'batch__name', 'semester_id__name')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('id', 'created_at', 'updated_at')
    inlines = [RoutineDataInline]

@admin.register(RoutineData)
class RoutineDataAdmin(admin.ModelAdmin):
    list_display = ('routine', 'day_of_week', 'course_id', 'teacher', 'room_id', 'time_slot', 'status', 'created_at', 'updated_at')
    list_filter = ('day_of_week', 'routine__batch', 'routine__semester_id', 'time_slot')
    search_fields = ('routine__name', 'course__name', 'teacher__first_name', 'teacher__last_name', 'room__room_number')
    readonly_fields = ('id', 'created_at', 'updated_at')
    raw_id_fields = ('routine', 'course', 'teacher', 'room', 'time_slot')
