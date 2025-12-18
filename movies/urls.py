from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('tmdb/search/', views.tmdb_search, name='tmdb_search'),
#    path('tmdb/import/<int:tmdb_id>/', views.tmdb_import, name='tmdb_import'),
]
