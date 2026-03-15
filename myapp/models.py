from django.db import models
from django.utils.safestring import mark_safe
# Create your models here.

class user(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    password = models.CharField(max_length=25)