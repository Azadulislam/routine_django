import django.db.models.deletion
import timeslot.models
from django.db import migrations, models

def convert_status_to_fk(apps, schema_editor):
    TimeSlot = apps.get_model('timeslot', 'TimeSlot')
    Status = apps.get_model('status', 'Status')
    for ts in TimeSlot.objects.all():
        status_obj, created = Status.objects.get_or_create(title=ts.status_char, type='time_slot')
        ts.status = status_obj
        ts.save()

def convert_fk_to_status(apps, schema_editor):
    TimeSlot = apps.get_model('timeslot', 'TimeSlot')
    for ts in TimeSlot.objects.all():
        ts.status_char = ts.status.title
        ts.save()

class Migration(migrations.Migration):

    dependencies = [
        ("status", "0001_initial"),
        ("timeslot", "0001_initial"),
    ]

    operations = [
        migrations.RenameField(
            model_name='timeslot',
            old_name='status',
            new_name='status_char',
        ),
        migrations.AddField(
            model_name='timeslot',
            name='status',
            field=models.ForeignKey(
                null=True, # Make it nullable temporarily
                on_delete=django.db.models.deletion.CASCADE,
                to='status.status',
                limit_choices_to={'type': 'time_slot'},
            ),
        ),
        migrations.RunPython(convert_status_to_fk, reverse_code=convert_fk_to_status),
        migrations.RemoveField(
            model_name='timeslot',
            name='status_char',
        ),
        migrations.AlterField(
            model_name='timeslot',
            name='status',
            field=models.ForeignKey(
                default=timeslot.models.get_default_status_pk,
                limit_choices_to={'type': 'time_slot'},
                on_delete=django.db.models.deletion.CASCADE,
                to='status.status',
            ),
        ),
    ]