from django.db import models

# Create your models here.
class Mymovie(models.Model):
    name=models.CharField(max_length=50)
    movie_name=models.CharField(max_length=50)
    movie_price=models.IntegerField()
    movie_time=models.CharField(max_length=50)

    def __str__(self):
        return self.name