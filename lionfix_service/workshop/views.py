from rest_framework import viewsets
from .permissions import IsAdminOrMechanic
from .models import Client, Vehicle, WorkOrder, LaborItem, PartItem, ChecklistPhoto
from .serializers import (
    ClientSerializer, VehicleSerializer, WorkOrderSerializer,
    LaborItemSerializer, PartItemSerializer, ChecklistPhotoSerializer
)

class ClientViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows clients to be viewed or edited.
    """
    queryset = Client.objects.all().order_by('name')
    serializer_class = ClientSerializer
    permission_classes = [IsAdminOrMechanic]

class VehicleViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows vehicles to be viewed or edited.
    """
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    permission_classes = [IsAdminOrMechanic]

class WorkOrderViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows work orders to be viewed or edited.
    """
    queryset = WorkOrder.objects.all()
    serializer_class = WorkOrderSerializer
    permission_classes = [IsAdminOrMechanic]

class LaborItemViewSet(viewsets.ModelViewSet):
    """
    API endpoint for labor items.
    """
    queryset = LaborItem.objects.all()
    serializer_class = LaborItemSerializer
    permission_classes = [IsAdminOrMechanic]

class PartItemViewSet(viewsets.ModelViewSet):
    """
    API endpoint for part items.
    """
    queryset = PartItem.objects.all()
    serializer_class = PartItemSerializer
    permission_classes = [IsAdminOrMechanic]

class ChecklistPhotoViewSet(viewsets.ModelViewSet):
    """
    API endpoint for checklist photos.
    """
    queryset = ChecklistPhoto.objects.all()
    serializer_class = ChecklistPhotoSerializer
    permission_classes = [IsAdminOrMechanic]
