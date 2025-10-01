from django.contrib import admin
from .models import TimeSlot

@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ('slot_name', 'start_time', 'end_time', 'status', 'created_at')
    prepopulated_fields = {'slug': ('slot_name',)}
    search_fields = ('slot_name', 'status')
    list_filter = ('status',)
    readonly_fields = ('id', 'created_at')