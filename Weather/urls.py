from django.urls import path,include
from .views import *

urlpatterns = [
    path('home/',show_home,name="show_home"),
    path('',WeatherInfo.as_view(),name="weather_form"),
    path('weather_information/',weathers_information,name="weather_information"),
    path('weather_info_5_days/',WeatherInfo5.as_view(),name="weather_info_5_days"),
    path('weather_information_5_days/',weathers_information_5_days,name="weather_information_5_days"),
]
