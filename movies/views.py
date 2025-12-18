from django.shortcuts import render, redirect
from django.db.models import Q
from django.conf import settings
import requests
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from .models import Movie

def home(request):
    # Get query parameters safely
    query = (request.GET.get('q') or '').strip()
    genre = (request.GET.get('genre') or 'all').strip().lower()

    # Base queryset
    movies_qs = Movie.objects.all()

    # Text search: title, description, and genre name
    if query:
        movies_qs = movies_qs.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(genres__name__icontains=query)
        ).distinct()

    # Genre filter from category buttons
    if genre != 'all':
        movies_qs = movies_qs.filter(genres__name__iexact=genre)

    # Order and limit
    movies = movies_qs.order_by('-avg_rating')[:50]

    context = {
        'movies': movies,
        'current_query': query,
        'current_genre': genre,
    }
    return render(request, 'movies/home.html', context)

@login_required
@staff_member_required
def tmdb_search(request):
    movies = []
    query = request.GET.get('q', '').strip()
    
    if request.method == 'POST' and request.POST.get('tmdb_id'):
        tmdb_id = request.POST['tmdb_id']
        messages.success(request, f'✅ Imported TMDB ID: {tmdb_id}')
        return redirect('tmdb_search')
    
    if query:
        url = 'https://api.themoviedb.org/3/search/movie'
        params = {
            'api_key': settings.TMDB_API_KEY,
            'query': query,
        }
        response = requests.get(url, params=params)
        movies = response.json().get('results', [])
    
    return render(request, 'movies/tmdb_search.html', {
        'movies': movies,
        'query': query,
    })
