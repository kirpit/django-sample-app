from django.db import models

# Create your models here.

class Me(models.Model):
  name = models.CharField(max_length=64)
  age = models.SmallIntegerField()

  def __str__(self):
    return self.name
