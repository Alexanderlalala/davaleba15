from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    duration_minutes = models.IntegerField()
    rating = models.FloatField()

    def __str__(self):
        return self.title


class Viewer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    is_subscribed = models.BooleanField(default=False)

    @property
    def full_name(self):
        return self.first_name + chr(32) + self.last_name

    def __str__(self):
        return self.full_name


class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    viewer = models.ForeignKey(Viewer, on_delete=models.CASCADE, null=True, blank=True)
    score = models.IntegerField()

    def __str__(self):
        return self.movie.title
