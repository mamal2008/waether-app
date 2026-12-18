from django import forms 
from .models import *

class WaetherForm(forms.Form):
    city_name=forms.CharField(max_length=100)
    