"""
URL configuration for routineapi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/", include("status.urls")),
    path("api/", include("semester.urls")),
    path("api/", include("batch_year.urls")),
    path("api/", include("departments.urls")),
    path("api/", include("teacher_management.urls")),
    path("api/", include("batch.urls")), # Added batch urls
    path("api/", include("routine.urls")),
    path("api/", include("classroom.urls")), # Added classroom urls    path("api/", include("organization.urls")),  # Organization/External API integration    path("api/", include("routine.urls")),
    path("api/", include("days.urls")), # Added days urls
    path("api/", include("timeslot.urls")), # Added timeslot urls
    path("api/", include("course.urls")),
    path("api/data_cache/", include("data_cache.urls")),
]
