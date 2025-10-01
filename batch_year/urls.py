from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BatchYearViewSet

router = DefaultRouter()
router.register(r'batch-years', BatchYearViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
