from django.db import models
from django.contrib.auth.models import User


class Pokemon(models.Model):
    name=models.CharField()
    type= models.CharField()
    HP=models.IntegerField()
    def __str__(self):
        return self.name
    user = models.ForeignKey(User, on_delete=models.CASCADE)

