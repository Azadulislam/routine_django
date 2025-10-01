from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RoutineViewSet, RoutineDataViewSet

router = DefaultRouter()
router.register(r'routines', RoutineViewSet)
router.register(r'routine-data', RoutineDataViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
