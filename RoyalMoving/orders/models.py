from django.db import models
from main.models import Address, Vehicle
from users.models import Driver

    
# заказ
class Order(models.Model):
    Address1 = models.CharField(max_length=1000)
    Address1_coordinates = models.CharField(max_length=1000, null=True, default=None)
    Address2 = models.CharField(max_length=1000)
    Address2_coordinates = models.CharField(max_length=1000, null=True, default=None)
    MoveSize = models.CharField(max_length=1000)
    ChooseData = models.DateField()
    YourName = models.CharField(max_length=1000)
    YourEmail = models.EmailField()
    PhoneNumber = models.CharField(max_length=1000)

    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True)

    '''loading_address = models.ForeignKey(
        Address,
        on_delete=models.CASCADE,
        related_name='loadings'
    )
    unloading_address = models.ForeignKey(
        Address,
        on_delete=models.CASCADE,
        related_name='unloadings'
    )'''

    #loading_date = models.DateTimeField()
    #unloading_date = models.DateTimeField(null=True, blank=True)

    status = models.CharField(
        max_length=50,
        choices=[
            ('new', 'Новый'),
            ('in_progress', 'В обработке'),
            ('done', 'Завершён'),
        ],
        default='new'
    )
    map = models.ImageField(null=True, default=None)
    deleted = models.DateField(null=True, blank=True, default=None)

    def __str__(self):
        return f'{self.YourName} - {self.Address1}'