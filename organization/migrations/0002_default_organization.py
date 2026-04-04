from django.db import migrations

def create_default_organization(apps, schema_editor):
    Organization = apps.get_model('organization', 'Organization')
    default_org, created = Organization.objects.get_or_create(
        code='DEFAULT',
        defaults={
            'name': 'Default Organization',
            'slug': 'default-organization',
            'email': 'admin@default.org',
            'external_id': 'DEFAULT_ORG_001',
            'status': 'active',
            'is_active': True
        }
    )
    
    # List of models to backfill
    models_to_backfill = [
        ('status', 'Status'),
        ('semester', 'Semester'),
        ('departments', 'Department'),
        ('teacher_management', 'Teacher'),
        ('classroom', 'Classroom'),
        ('batch', 'Batch'),
        ('batch_year', 'BatchYear'),
        ('days', 'Day'),
        ('routine', 'Routine'),
        ('routine', 'RoutineData'),
        ('course', 'Course'),
        ('timeslot', 'TimeSlot'),
    ]
    
    for app_label, model_name in models_to_backfill:
        try:
            Model = apps.get_model(app_label, model_name)
            # Update all existing records to the default organization
            # We use is_global=True for Status as a safe default for shared data
            if model_name == 'Status':
                Model.objects.all().update(organization=default_org, is_global=True)
            else:
                Model.objects.all().update(organization=default_org)
        except LookupError:
            print(f"Skipping {app_label}.{model_name} as it was not found.")

def rollback_default_organization(apps, schema_editor):
    Organization = apps.get_model('organization', 'Organization')
    Organization.objects.filter(code='DEFAULT').delete()

class Migration(migrations.Migration):

    dependencies = [
        ('organization', '0001_initial'),
        ('status', '0002_status_is_global_status_organization'),
        ('semester', '0004_semester_is_global_semester_organization'),
        ('departments', '0003_department_is_global_department_organization'),
        ('teacher_management', '0003_teacher_is_global_teacher_organization'),
        ('classroom', '0002_classroom_is_global_classroom_organization'),
        ('batch', '0002_batch_is_global_batch_organization'),
        ('batch_year', '0002_batchyear_is_global_batchyear_organization'),
        ('days', '0003_day_is_global_day_organization'),
        ('routine', '0004_routine_is_global_routine_organization_and_more'),
        ('course', '0002_course_is_global_course_organization'),
        ('timeslot', '0003_timeslot_is_global_timeslot_organization'),
    ]

    operations = [
        migrations.RunPython(create_default_organization, rollback_default_organization),
    ]
