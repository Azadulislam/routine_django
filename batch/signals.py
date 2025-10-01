import json
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Batch
from django.core.serializers import serialize
import os
from django.conf import settings

def export_batch_data():
    batches = Batch.objects.all()
    data = json.loads(serialize('json', batches))
    
    file_path = os.path.join(settings.DATA_CACHE_DIR, 'batches.json')
    if not os.path.exists(settings.DATA_CACHE_DIR):
        os.makedirs(settings.DATA_CACHE_DIR)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

@receiver(post_save, sender=Batch)
def batch_post_save(sender, instance, created, **kwargs):
    export_batch_data()

@receiver(post_delete, sender=Batch)
def batch_post_delete(sender, instance, **kwargs):
    export_batch_data()
