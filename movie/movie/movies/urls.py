from django.urls import path
from movies import views    

urlpatterns = [
    path('movies/', views.movie_list, name='movie_list'),       
]