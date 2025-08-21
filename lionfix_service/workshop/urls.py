from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ClientViewSet, VehicleViewSet, WorkOrderViewSet,
    LaborItemViewSet, PartItemViewSet, ChecklistPhotoViewSet
)

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r'clients', ClientViewSet)
router.register(r'vehicles', VehicleViewSet)
router.register(r'work-orders', WorkOrderViewSet)
router.register(r'labor-items', LaborItemViewSet)
router.register(r'part-items', PartItemViewSet)
router.register(r'checklist-photos', ChecklistPhotoViewSet)

# The API URLs are now determined automatically by the router.
urlpatterns = [
    path('', include(router.urls)),
]
