from django.db import models
from datetime import date
from users.models import Driver


# автомобиль
class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    registration_number = models.CharField(max_length=20)  # номер
    vin = models.CharField(max_length=50, blank=True)

    max_load_kg = models.PositiveIntegerField()  # грузоподъёмность
    volume_m3 = models.FloatField(null=True, blank=True)

    manufacture_year = models.PositiveIntegerField()

    is_active = models.BooleanField(default=True)
    
    tachograph_card_number = models.CharField(max_length=50, blank=True)
    tachograph_expiry_date = models.DateField(null=True, blank=True)

    # driver = models.ForeignKey(
    #     Driver,
    #     on_delete=models.SET_NULL,
    #     null=True,
    #     blank=True,
    #     related_name='vehicles'
    # )

    def __str__(self):
        return f'{self.brand} {self.model}'
    
# адрес
class Address(models.Model):
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

    street = models.CharField(max_length=255)
    house = models.CharField(max_length=50)

    postal_code = models.CharField(max_length=20, blank=True)

    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    comment = models.TextField(blank=True)

    def __str__(self):
        return f'{self.city}, {self.street} {self.house}'