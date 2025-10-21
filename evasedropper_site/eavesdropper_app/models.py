from django.db import models

class Threat(models.Model):
    title = models.CharField(max_length=100)
    summary = models.CharField(max_length=255)
    description = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title