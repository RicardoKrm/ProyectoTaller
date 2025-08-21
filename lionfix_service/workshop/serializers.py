from rest_framework import serializers
from .models import Client, Vehicle, WorkOrder, LaborItem, PartItem, ChecklistPhoto

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ['id', 'name', 'email', 'phone', 'address', 'vehicles']
        read_only_fields = ['vehicles']

class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = ['id', 'client', 'license_plate', 'brand', 'model', 'year', 'vin']

class LaborItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = LaborItem
        fields = ['id', 'description', 'hours', 'cost_per_hour', 'total_cost']
        read_only_fields = ['total_cost']

class PartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PartItem
        fields = ['id', 'name', 'quantity', 'unit_cost', 'total_cost']
        read_only_fields = ['total_cost']

class ChecklistPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistPhoto
        fields = ['id', 'photo', 'notes', 'stage', 'uploaded_at']

class WorkOrderSerializer(serializers.ModelSerializer):
    labor_items = LaborItemSerializer(many=True, required=False)
    part_items = PartItemSerializer(many=True, required=False)
    checklist_photos = ChecklistPhotoSerializer(many=True, read_only=True) # Read-only for now, upload handled separately

    class Meta:
        model = WorkOrder
        fields = [
            'id', 'vehicle', 'client', 'status', 'diagnosis',
            'third_party_services', 'created_at', 'updated_at',
            'labor_items', 'part_items', 'checklist_photos'
        ]
        read_only_fields = ['client']

    def create(self, validated_data):
        labor_items_data = validated_data.pop('labor_items', [])
        part_items_data = validated_data.pop('part_items', [])
        work_order = WorkOrder.objects.create(**validated_data)
        for labor_item_data in labor_items_data:
            LaborItem.objects.create(work_order=work_order, **labor_item_data)
        for part_item_data in part_items_data:
            PartItem.objects.create(work_order=work_order, **part_item_data)
        return work_order

    def update(self, instance, validated_data):
        # Basic update for WorkOrder fields
        instance.status = validated_data.get('status', instance.status)
        instance.diagnosis = validated_data.get('diagnosis', instance.diagnosis)
        instance.third_party_services = validated_data.get('third_party_services', instance.third_party_services)
        instance.save()

        # For simplicity, this update implementation will clear and re-create line items.
        # A more sophisticated implementation might match by ID and update existing ones.

        # Labor items
        if 'labor_items' in validated_data:
            instance.labor_items.all().delete()
            labor_items_data = validated_data.pop('labor_items', [])
            for labor_item_data in labor_items_data:
                LaborItem.objects.create(work_order=instance, **labor_item_data)

        # Part items
        if 'part_items' in validated_data:
            instance.part_items.all().delete()
            part_items_data = validated_data.pop('part_items', [])
            for part_item_data in part_items_data:
                PartItem.objects.create(work_order=instance, **part_item_data)

        return instance
