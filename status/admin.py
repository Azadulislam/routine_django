from django.contrib import admin
from .models import Status

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'type', 'description')
    prepopulated_fields = {'slug': ('title',)}