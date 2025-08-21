from django.db import models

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
    labor = models.TextField(blank=True, help_text="Descripción de la mano de obra y costos.")
    parts_used = models.TextField(blank=True, help_text="Descripción de los repuestos utilizados y costos.")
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
