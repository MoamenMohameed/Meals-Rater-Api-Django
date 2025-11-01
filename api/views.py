from django.shortcuts import render
from rest_framework import viewsets
from .models import *
from .serializer import *
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

class MealViewSets(viewsets.ModelViewSet):
    queryset = Meal.objects.all()
    serializer_class = MealSerialzer

    @action(detail=True, methods=['POST'])
    def rate_meal(self,request,pk=None):
        if 'stars' in request.data :  
            meal = Meal.objects.get(pk=pk)
            stars = request.data.get('stars')
            username = request.data.get('username')
            user  = User.objects.get(username=username)
            try:
                rate = Rate.objects.get(meal=meal.id, user=user.id)
                rate.stars = stars
                rate.save()
                serializer = RateSerialzer(rate , many=False)
                json = {
                        'message': 'Meal Rate Updated',
                        'result': serializer.data
                    }
                return Response(json , status=status.HTTP_200_OK)
            
            except :
                rating = Rate.objects.create(stars=stars, meal=meal, user=user)
                serializer = RateSerialzer(rating, many=False)
                json = {
                        'message': 'Meal Rate Created',
                        'result': serializer.data
                    }
                return Response(json , status=status.HTTP_201_CREATED)
        else:
            json = {
                'message': 'stars not provided'
            }
            return Response(json , status=status.HTTP_400_BAD_REQUEST)

class RateViewSets(viewsets.ModelViewSet):
    queryset = Rate.objects.all()
    serializer_class = RateSerialzer