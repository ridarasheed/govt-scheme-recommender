from django.urls import path
from . import views

app_name = 'schemes'

urlpatterns = [
    path('', views.scheme_list, name='scheme_list'),
    path('saved/', views.saved_schemes_list, name='saved_schemes'),
    path('scheme/<slug:slug>/', views.scheme_detail, name='scheme_detail'),
    path('scheme/<slug:slug>/save/', views.save_scheme, name='save_scheme'),
]