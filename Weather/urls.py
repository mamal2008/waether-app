from django.urls import path,include
from .views import *

urlpatterns = [
    path('home/',show_home,name="show_home"),
    path('',WeatherInfo.as_view(),name="weather_form"),
    path('weather_information',weathers_information,name="weather_information")
]
