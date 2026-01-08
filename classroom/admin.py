from django.contrib import admin
from .models import Classroom
from status.models import Status

class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'building', 'capacity', 'status', 'slug')
    search_fields = ('room_number', 'building')
    prepopulated_fields = {'slug': ('building', 'room_number')}

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "status":
            kwargs["queryset"] = Status.objects.filter(type='class_room')
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

admin.site.register(Classroom, ClassroomAdmin)