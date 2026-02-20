from django.db import models

class Event(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    location = models.CharField(max_length=100)
    venue = models.CharField(max_length=100)
    is_ppv = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.date})"
