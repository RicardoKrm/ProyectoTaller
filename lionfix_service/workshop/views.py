from rest_framework import viewsets
from .models import Client, Vehicle, WorkOrder
from .serializers import ClientSerializer, VehicleSerializer, WorkOrderSerializer

class ClientViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows clients to be viewed or edited.
    """
    queryset = Client.objects.all().order_by('name')
    serializer_class = ClientSerializer

class VehicleViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows vehicles to be viewed or edited.
    """
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer

class WorkOrderViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows work orders to be viewed or edited.
    """
    queryset = WorkOrder.objects.all()
    serializer_class = WorkOrderSerializer
