from rest_framework import serializers
from .models import *

class MealSerialzer(serializers.ModelSerializer):
    class Meta:
        model = Meal
        fields = ('id','title','description',)

class RateSerialzer(serializers.ModelSerializer):
    class Meta:
        model = Rate
        fields = ('id','user','stars','meal',)

