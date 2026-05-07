from django.db import models
from django.utils.text import slugify
import uuid
from status.models import Status
from organization.models import BaseTenantModel, BaseOrganizationModel

def get_default_status_pk():
    try:
        return Status.objects.get(slug='available-time_slot').pk
    except Status.DoesNotExist:
        return None

class TimeSlot(BaseTenantModel):
    id = models.AutoField(primary_key=True)
    start_time = models.TimeField()
    end_time = models.TimeField()
    slot_name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    status = models.ForeignKey(Status, on_delete=models.CASCADE, default=get_default_status_pk, limit_choices_to={'type': 'time_slot'})
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['start_time']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.slot_name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.slot_name} ({self.start_time}-{self.end_time})"