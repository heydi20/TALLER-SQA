from django.db import models

class Pokemon(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)  
    height = models.IntegerField()
    weight = models.IntegerField()
    sprites = models.URLField(blank=True, null=True)  

    def __str__(self):
        return self.name
