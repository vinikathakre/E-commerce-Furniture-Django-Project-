from django.db import models

# Create your models here.
class Furniture(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    size = models.CharField(max_length=50)
    company = models.CharField(max_length=100)
    image = models.ImageField(upload_to='image/')
    
    def __str__(self):
        return self.name
