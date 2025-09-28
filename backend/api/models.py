from django.db import models

# Create your models here.
class parking(models.Model):
    slot=models.TextField(blank=True,null=True)
    address=models.TextField(blank=True,null=True,max_length=20)
    time=models.DateTimeField(blank=True,null=True)

