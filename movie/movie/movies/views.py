from django.shortcuts import render
from .models import Movie
from movies import views

def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'index.html', {'movies': movies})


# Create your views here.
