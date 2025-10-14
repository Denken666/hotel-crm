from django.db import models

class Room(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'available', 'Available'
        OCCUPIED = 'occupied', 'Occupied'
        RESERVED = 'reserved', 'Reserved'
        MAINTENANCE = 'maintenance', 'Maintenance'

    number = models.PositiveIntegerField(unique=True, verbose_name="Номер комнаты")
    room_type = models.CharField(max_length=50, verbose_name="Тип комнаты")
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за ночь")
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE,
        verbose_name="Статус"
    )

    def __str__(self):
        return f"Комната {self.number} ({self.get_status_display()})"

    class Meta:
        verbose_name = "Комната"
        verbose_name_plural = "Комнаты"
