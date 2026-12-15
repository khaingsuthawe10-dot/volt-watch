from django.db import models

class SensorReading(models.Model):
    panel_name = models.CharField(max_length=100)
    voltage = models.FloatField()
    current = models.FloatField()
    temperature = models.FloatField()
    is_alert = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)
