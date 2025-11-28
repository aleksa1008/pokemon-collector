from django.db import models

class Pokemon(models.Model):
    name=models.CharField()
    type= models.CharField()
    HP=models.IntegerField()
    def __str__(self):
        return self.name