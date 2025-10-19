from django.urls import path
from . import views

urlpatterns = [
    path('status', views.get_status_data, name='status-data'),
    path('classrooms', views.get_classrooms, name='classrooms-data'),
]