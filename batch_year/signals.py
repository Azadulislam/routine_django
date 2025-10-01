import json
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import BatchYear
from django.conf import settings
import os
from datetime import datetime

class DateTimeEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

def export_batch_year_data():
    data = list(BatchYear.objects.values('year_id', 'title', 'slug', 'code', 'created_at'))
    file_path = os.path.join(settings.DATA_CACHE_DIR, 'batch_year.json')
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4, cls=DateTimeEncoder)

@receiver(post_save, sender=BatchYear)
def save_batch_year_signal(sender, instance, **kwargs):
    export_batch_year_data()

@receiver(post_delete, sender=BatchYear)
def delete_batch_year_signal(sender, instance, **kwargs):
    export_batch_year_data()
