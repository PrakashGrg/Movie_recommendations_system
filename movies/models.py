from django.db import models

class Genre(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self): return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    poster = models.ImageField(upload_to='posters/')
    avg_rating = models.FloatField(default=0)  # Renamed from 'rating'
    imdb_rating = models.FloatField(default=0)
    genres = models.ManyToManyField(Genre)
    trailer_url = models.URLField(blank=True)
    runtime = models.IntegerField()
    release_year = models.IntegerField()
    
    class Meta:
        ordering = ['-avg_rating']
    
    def __str__(self): return self.title

class Rating(models.Model):
    user = models.ForeignKey('accounts.CustomUser', on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='user_ratings')  # FIX: related_name
    stars = models.IntegerField(choices=[(i, i) for i in range(1, 6)])

class Watchlist(models.Model):
    user = models.ForeignKey('accounts.CustomUser', on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)
