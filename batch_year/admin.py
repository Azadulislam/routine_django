from django.contrib import admin
from .models import BatchYear

@admin.register(BatchYear)
class BatchYearAdmin(admin.ModelAdmin):
    list_display = ('year_id', 'title', 'code', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'code')
