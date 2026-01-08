# Generated migration to add code field to Semester model

from django.db import migrations, models


def populate_semester_codes(apps, schema_editor):
    Semester = apps.get_model('semester', 'Semester')
    for i, semester in enumerate(Semester.objects.all(), 1):
        semester.code = f"{i}{'st' if i == 1 else 'nd' if i == 2 else 'rd' if i == 3 else 'th'}"
        semester.save()


class Migration(migrations.Migration):

    dependencies = [
        ('semester', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='semester',
            name='code',
            field=models.CharField(default='1st', max_length=10),
        ),
        migrations.RunPython(populate_semester_codes),
        migrations.AlterField(
            model_name='semester',
            name='code',
            field=models.CharField(max_length=10, unique=True),
        ),
    ]