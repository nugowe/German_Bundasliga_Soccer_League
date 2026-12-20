from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='core'),
    path('season-countdown/', views.season_countdown, name='season-countdown'),
    path('standings/', views.standings, name='standings'),
    path('teams/', views.teams, name='teams'),
    path('matches/', views.matches, name='matches'),
]
