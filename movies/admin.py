from django.contrib import admin
from .models import Movie, Genre, Rating, Watchlist

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    pass

class RatingInline(admin.TabularInline):
    model = Rating
    extra = 0

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'avg_rating', 'release_year']
    list_filter = ['genres']
    inlines = [RatingInline]
    search_fields = ['title']

admin.site.register(Rating)
admin.site.register(Watchlist)
