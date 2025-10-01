from django.contrib import admin
from .models import Batch

class BatchAdmin(admin.ModelAdmin):
    list_display = ('batch_name', 'department', 'start_year', 'end_year', 'advisor', 'status', 'slug')
    search_fields = ('batch_name', 'department__dept_name')
    prepopulated_fields = {'slug': ('batch_name',)}
    raw_id_fields = ('department', 'advisor', 'status')

admin.site.register(Batch, BatchAdmin)