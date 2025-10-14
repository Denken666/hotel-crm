from django.db import models

class Room(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'доступна', 'Доступна'
        OCCUPIED = 'занята', 'Занята'
        RESERVED = 'забронирована', 'Забронирована'
        MAINTANCE = 'тех работа', 'Тех работа'

    class Type(models.TextChoices):
        ECONOM = 'эконом', 'Эконом'
        STANDART = 'стандарт', 'Стандарт'
        BUISENESS = 'бизнес', 'Бизнес'
        LUX = 'люкс', 'Люкс',
        NONE = 'не определён', 'Не определён'

    number = models.PositiveIntegerField(unique=True, verbose_name="Номер комнаты")
    room_type = models.CharField(max_length=50, verbose_name="Тип комнаты", choices=Type.choices,
        default=Type.NONE,)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за ночь")
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.MAINTANCE,
        verbose_name="Статус"
    )

    def __str__(self):
        return f"Комната {self.number} ({self.get_status_display()})"

    class Meta:
        verbose_name = "Комната"
        verbose_name_plural = "Комнаты"
