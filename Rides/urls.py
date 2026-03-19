from django.urls import path
from Rides.views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('users', UserViewSet, basename='users')
router.register(r'rides', RideViewSet)

urlpatterns =  router.urls