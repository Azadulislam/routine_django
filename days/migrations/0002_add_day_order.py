# Generated migration to add order field to Day model

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('days', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='day',
            name='order',
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.AlterModelOptions(
            name='day',
            options={'ordering': ['order', 'id'], 'verbose_name': 'Day', 'verbose_name_plural': 'Days'},
        ),
    ]