import requests
from django.conf import settings

BASE_URL = "https://api.themoviedb.org/3"

def tmdb_search_movies(query, page=1):
    params = {
        "api_key": settings.TMDB_API_KEY,
        "query": query,
        "page": page,
        "include_adult": False,
    }
    r = requests.get(f"{BASE_URL}/search/movie", params=params)
    r.raise_for_status()
    return r.json()

def tmdb_movie_details(tmdb_id):
    params = {"api_key": settings.TMDB_API_KEY, "append_to_response": "credits"}
    r = requests.get(f"{BASE_URL}/movie/{tmdb_id}", params=params)
    r.raise_for_status()
    return r.json()
