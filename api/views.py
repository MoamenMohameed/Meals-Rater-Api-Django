from django.shortcuts import render
from rest_framework import viewsets
from .models import *
from .serializer import *

class MealViewSets(viewsets.ModelViewSet):
    queryset = Meal.objects.all()
    serializer_class = MealSerialzer
class RateViewSets(viewsets.ModelViewSet):
    queryset = Rate.objects.all()
    serializer_class = RateSerialzer