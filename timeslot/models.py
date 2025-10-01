from django.db import models
from django.utils.text import slugify
import uuid

class TimeSlot(models.Model):
    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Unavailable', 'Unavailable'),
        ('Break', 'Break'),
    ]

    id = models.AutoField(primary_key=True)
    start_time = models.TimeField()
    end_time = models.TimeField()
    slot_name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Available')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['start_time']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.slot_name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.slot_name} ({self.start_time}-{self.end_time})"