from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    date = models.DateField()
    start = models.TimeField(null=True)
    end = models.TimeField(null=True)
    completed = models.BooleanField(default=False)
