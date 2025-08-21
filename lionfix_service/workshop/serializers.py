from rest_framework import serializers
from .models import Client, Vehicle, WorkOrder

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ['id', 'name', 'email', 'phone', 'address', 'vehicles']
        read_only_fields = ['vehicles']

class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = ['id', 'client', 'license_plate', 'brand', 'model', 'year', 'vin']

class WorkOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkOrder
        fields = [
            'id', 'vehicle', 'client', 'status', 'diagnosis', 'labor',
            'parts_used', 'third_party_services', 'created_at', 'updated_at'
        ]
        read_only_fields = ['client']
