from django.db import models

class Weather(models.Model):
    id_city=models.IntegerField()
    name=models.CharField(max_length=100)
    temp=models.FloatField()
    humidity=models.CharField(max_length=100)
    description=models.TextField()
    icon=models.CharField(max_length=10,null=True)
    date=models.DateTimeField(auto_now_add=True)

class Weather5Days(models.Model):
    id_city=models.IntegerField()
    name=models.CharField(max_length=100)
    temp=models.FloatField()
    humidity=models.CharField(max_length=100)
    description=models.TextField()
    icon=models.CharField(max_length=10,null=True)
    date=models.DateTimeField(auto_now_add=True)