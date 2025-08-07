from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom user model
class Reg(AbstractUser):
    password = models.CharField(max_length=100)
    pass

# models.py
from django.db import models

class Movie(models.Model):
    imdb_id = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=255)
    year = models.CharField(max_length=4)
    director = models.CharField(max_length=255, blank=True, null=True)
    plot = models.TextField(blank=True, null=True)
    actors = models.CharField(max_length=255, blank=True, null=True)
    genre = models.CharField(max_length=255, blank=True, null=True)
    poster = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title



class Watchlist(models.Model):
    user = models.ForeignKey(Reg, on_delete=models.CASCADE)  # Link wishlist to user
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'movie')  # Prevent duplicate wishlist items

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"

from django.db import models

class Admin_Reg(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
