from django.db import models
from django.contrib.auth.models import User

class Client(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name

class Vehicle(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='vehicles')
    license_plate = models.CharField(max_length=20, unique=True)
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.PositiveIntegerField()
    vin = models.CharField(max_length=17, unique=True, blank=True, null=True)

    def __str__(self):
        return f"{self.brand} {self.model} ({self.license_plate})"

class WorkOrder(models.Model):
    STATUS_CHOICES = [
        ('received', 'Recepcionado'),
        ('diagnosis', 'En diagnóstico'),
        ('waiting_approval', 'Esperando aprobación'),
        ('in_repair', 'En reparación'),
        ('quality_control', 'Control de calidad'),
        ('ready_for_delivery', 'Listo para entrega'),
        ('invoiced', 'Facturado'),
    ]

    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, related_name='work_orders')
    client = models.ForeignKey(Client, on_delete=models.PROTECT, related_name='work_orders')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='received')

    diagnosis = models.TextField(blank=True)
    third_party_services = models.TextField(blank=True, help_text="Descripción de servicios de terceros y costos.")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"OT-{self.id} for {self.vehicle}"

    def save(self, *args, **kwargs):
        # Ensure the client of the work order is the owner of the vehicle
        if self.vehicle and self.vehicle.client:
            self.client = self.vehicle.client
        super().save(*args, **kwargs)


class LaborItem(models.Model):
    work_order = models.ForeignKey(WorkOrder, on_delete=models.CASCADE, related_name='labor_items')
    description = models.CharField(max_length=255)
    hours = models.DecimalField(max_digits=5, decimal_places=2)
    cost_per_hour = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def total_cost(self):
        return self.hours * self.cost_per_hour

    def __str__(self):
        return f"{self.description} for OT-{self.work_order.id}"


class PartItem(models.Model):
    work_order = models.ForeignKey(WorkOrder, on_delete=models.CASCADE, related_name='part_items')
    name = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=1)
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def total_cost(self):
        return self.quantity * self.unit_cost

    def __str__(self):
        return f"{self.quantity} x {self.name} for OT-{self.work_order.id}"


class ChecklistPhoto(models.Model):
    STAGE_CHOICES = [
        ('reception', 'Recepción'),
        ('delivery', 'Entrega'),
    ]
    work_order = models.ForeignKey(WorkOrder, on_delete=models.CASCADE, related_name='checklist_photos')
    photo = models.ImageField(upload_to='checklist_photos/')
    notes = models.TextField(blank=True)
    stage = models.CharField(max_length=20, choices=STAGE_CHOICES)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Photo for OT-{self.work_order.id} at {self.get_stage_display()} stage"


class Profile(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('mechanic', 'Mechanic'),
        ('client', 'Client'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.user.username}'s Profile - {self.get_role_display()}"
