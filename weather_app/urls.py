
from django.urls import path

from weather_app import views


urlpatterns = [
    path('',views.home,name="home"),
    path('weather',views.weather,name="Weather")
]
