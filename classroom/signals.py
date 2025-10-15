import json
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Classroom
from django.core.serializers import serialize
import os
from django.conf import settings

def export_classroom_data():
    classrooms = Classroom.objects.all()
    # Use Django's serializer to get data in a standard format
    # This will include model and pk, which might be useful.
    # If a simpler format is needed, a custom serialization loop can be used.
    data = json.loads(serialize('json', classrooms))
    
    # Define the path for the JSON file
    # Assuming the JSON file will be in the same directory as signals.py
    file_path = os.path.join(settings.DATA_CACHE_DIR, 'classrooms.json')
    if not os.path.exists(settings.DATA_CACHE_DIR):
        os.makedirs(settings.DATA_CACHE_DIR)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

@receiver(post_save, sender=Classroom)
def classroom_post_save(sender, instance, created, **kwargs):
    export_classroom_data()

@receiver(post_delete, sender=Classroom)
def classroom_post_delete(sender, instance, **kwargs):
    export_classroom_data()
