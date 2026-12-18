from django.shortcuts import render,redirect
from django.views import View
from django.contrib import messages
from .forms import *
import requests

class WeatherInfo(View):
    def post(self,request):
      url="https://api.openweathermap.org/data/2.5/weather"
      appid="168bd86a03b05cb82d0fe04cb6486a4b"
      q=request.POST['city_name']
      params={'q':q,"units":"metric","appid":appid}
      response=requests.get(url=url,params=params)
      if response.status_code == 200: 
        result=response.json()
        id_city=result['id']
        name=result['name']
        temp=result['main']['temp']
        humidity=result['main']['humidity']
        description=result['weather'][0]['description']
        Weather.objects.create(id_city=id_city,name=name,temp=temp,humidity=humidity,description=description)
        filter_result=Weather.objects.filter(name=result['name'])
        print(filter_result)
        return render(request,"Weather/weather_information.html",{"filter_result":filter_result})
      else:
        return redirect("weather_form")
    
    def get(self,request):
        form=WaetherForm()
        return render(request,'Weather/weather_form.html',{"form":form})



def weathers_information(request):
    all_weathers=Weather.objects.all()
    return render(request,"Weather/weather_information.html",{"all_weathers":all_weathers})
  
  
  
def show_home(request):
  return render(request,"Weather/home.html")