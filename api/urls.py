from rest_framework import routers
from .views import RateViewSets , MealViewSets
from django.urls import path,include


router = routers.DefaultRouter()
router.register('meals', MealViewSets)
router.register('ratings', RateViewSets)

urlpatterns = [
    path("",include(router.urls))
]
