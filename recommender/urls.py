# recommender/urls.py

from django.urls import path
from . import views

app_name = 'recommender'

urlpatterns = [
    path('', views.recommend_view, name='recommend'),
]