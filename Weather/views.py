from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.views import View
from django.contrib import messages
from .forms import *
import requests

class WeatherInfo(View):
    def post(self,request):
      url1="https://geocoding-api.open-meteo.com/v1/search"
      name=request.POST["city_name"]
      count=1
      format="json"
      params={"name":name,"count":count,"format":format}
      response1=requests.get(url=url1,params=params)
      if response1.status_code == 200 :
        re=response1.json()
        if not re.get("results"):
          messages.error(request,"doesnt exists the city")
          return redirect("weather_form")
        latitude=re["results"][0]['latitude']
        longitude=re["results"][0]['longitude']
        url2="https://api.openweathermap.org/data/2.5/weather"
        appid="168bd86a03b05cb82d0fe04cb6486a4b"
        params={"appid":appid,"lat":latitude,"lon":longitude,"units":"metric"}
        response2=requests.get(url=url2,params=params)
        if response2.status_code == 200 :
          re2=response2.json()
          id_city=re2["id"]
          city_name=re2["name"]
          temp=re2["main"]["temp"]
          humidity=re2["main"]["humidity"]
          description=re2["weather"][0]["description"]
          icon=re2["weather"][0]["icon"]
          Weather.objects.create(id_city=id_city,name=city_name,temp=temp,humidity=humidity,description=description,icon=icon)
          filter_result = Weather.objects.filter(name=city_name).order_by("-id")
          return render(request,"Weather/weather_information.html",{"filter_result":filter_result[:6],"id_city":id_city,"name":city_name,"temp":temp,"humidity":humidity,"description":description,"icon":icon})
        else:
          messages.error(request,"please try again")
          return redirect("weather_form")
      else:
        messages.error(request,"there isnt name`s city")
        return redirect("weather_form")
          
               
    def get(self,request):
        form=WaetherForm()
        return render(request,'Weather/weather_form.html',{"form":form})



def weathers_information(request):
    all_weathers=Weather.objects.all().order_by("-id")
    return render(request,"Weather/weather_information.html",{"all_weathers":all_weathers[:6]})
  
  
  
def show_home(request):
  return render(request,"Weather/home.html")