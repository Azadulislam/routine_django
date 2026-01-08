from django.contrib import admin
from .models import Day

@admin.register(Day)
class DayAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'status', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'status')
    list_filter = ('status',)
    readonly_fields = ('id', 'created_at')
    ordering = ('order',)