from django.urls import path, include
from rest_framework.routers import DefaultRouter
from organization.views import (
    OrganizationViewSet,
    SyncConfigurationViewSet,
    SyncLogViewSet,
    my_permissions_view,
)

# Create routers
router = DefaultRouter()
router.register(r"organizations", OrganizationViewSet, basename="organization")
router.register(r"sync-config", SyncConfigurationViewSet, basename="sync-config")
router.register(r"sync-logs", SyncLogViewSet, basename="sync-logs")

app_name = "organization"

urlpatterns = [
    path("", include(router.urls)),
    path("my-permissions/", my_permissions_view, name="my-permissions"),
]
