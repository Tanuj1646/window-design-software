

# Create your models here.
from django.db import models

TYPOLOGY_CHOICES = [
    ('Sliding', 'Sliding'),
    ('Casement', 'Casement'),
    ('Fixed', 'Fixed'),
]

GLASS_CHOICES = [
    ('Clear', 'Clear'),
    ('Tinted', 'Tinted'),
]

FINISH_CHOICES = [
    ('White', 'White'),
    ('Black', 'Black'),
]

class Window(models.Model):
    code = models.CharField(max_length=50)
    width = models.FloatField()
    height = models.FloatField()
    typology = models.CharField(max_length=50, choices=TYPOLOGY_CHOICES)
    mesh = models.BooleanField(default=False)
    glass_type = models.CharField(max_length=50, choices=GLASS_CHOICES)
    finish = models.CharField(max_length=50, choices=FINISH_CHOICES)

    def __str__(self):
        return self.code