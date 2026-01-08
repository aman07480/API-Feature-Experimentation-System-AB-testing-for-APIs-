# experiments/models.py
from django.db import models

class Experiment(models.Model):
    key = models.CharField(max_length=100, unique=True)
    variants = models.JSONField()  # ["A", "B"]
    is_active = models.BooleanField(default=True)
