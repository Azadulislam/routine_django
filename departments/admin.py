from django.contrib import admin
from .models import Department

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('department_id','department_name', 'department_code', 'slug', 'status', 'created_at')
    prepopulated_fields = {'slug': ('department_name',)}
    list_filter = ('status', 'created_at')
    search_fields = ('department_name', 'department_code')