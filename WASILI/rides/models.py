from django.db import models
from django.conf import settings

class Trip(models.Model):
    STATUS_CHOICES = [
        ('requested','requested'),
        ('offered','offered'),
        ('accepted','accepted'),
        ('enroute_to_pickup','enroute_to_pickup'),
        ('on_trip','on_trip'),
        ('completed','completed'),
        ('cancelled','cancelled'),
    ]
    rider = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='rides', on_delete=models.CASCADE)
    driver = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='drives', null=True, blank=True, on_delete=models.SET_NULL)
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='requested')
    pickup_lat = models.FloatField(null=True, blank=True)
    pickup_lng = models.FloatField(null=True, blank=True)
    drop_lat = models.FloatField(null=True, blank=True)
    drop_lng = models.FloatField(null=True, blank=True)
    fare_estimate = models.FloatField(null=True, blank=True)
    fare_final = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)