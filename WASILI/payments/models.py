from django.db import models
from django.conf import settings
from rides.models import Trip

class Payment(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    amount = models.FloatField()
    method = models.CharField(max_length=32)
    provider_txn_id = models.CharField(max_length=128, null=True, blank=True)
    status = models.CharField(max_length=32, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)