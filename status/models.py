from django.db import models
from django.utils.text import slugify
from organization.models import BaseTenantModel

# Create your models here.

class Status(BaseTenantModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    type = models.CharField(max_length=50)
    description = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.title}-{self.type}")
        super(Status, self).save(*args, **kwargs)

    def __str__(self):
        return self.title