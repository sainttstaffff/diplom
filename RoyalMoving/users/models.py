from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'admin', 'Админ'
        MANAGER = 'manager', 'Менеджер'
        DRIVER = 'driver', 'Водитель'
        LOADER = 'loader', 'Грузчик'

    role = models.CharField(max_length=20, choices=Role.choices)

    # заменяем стандартные поля
    first_name = None
    last_name = None
    #username = None

    surname = models.CharField(max_length=1000)
    name = models.CharField(max_length=1000)
    patr = models.CharField(max_length=1000, null=True, blank=True)

    date_of_birth = models.DateField(null=True, blank=True)
    passport_series = models.CharField(max_length=4, null=True)
    passport_number = models.CharField(max_length=6, null=True)
    passport_issue_date = models.DateField(null=True)
    passport_issued_by = models.CharField(max_length=200, null=True)
    inn = models.CharField(max_length=12, null=True)
    phone = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='photos/', null=True, blank=True)

    hire_date = models.DateField(
        verbose_name=("Дата приема на работу"),
        #help_text=("Дата официального трудоустройства"),
        null=True
    )
    termination_date = models.DateField(
        verbose_name=("Дата увольнения"),
        null=True,
        blank=True
    )

    def __str__(self):
        return f'{self.surname} {self.name}'
    
# категории прав
class LicenseCategory(models.Model):
    code = models.CharField(max_length=5)  # B, C, CE
    description = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.code} ({self.description})'

# водитель
class Driver(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='driver_profile')

    categories = models.ManyToManyField(LicenseCategory)
    # class Category(models.TextChoices):
    #     М = 'M', 'Мопеды' 
    #     А = 'A', 'Мотоциклы'
    #     А1 = 'A1', 'Легкие мотоциклы (объем двигателя 50–125 куб. см)'
    #     В = 'B', 'Легковые автомобили'
    #     В1 = 'B1', 'Трициклы и квадрициклы'
    #     ВЕ = 'BE', 'Легковые автомобили с тяжелым прицепом (более 750 кг)'
    #     С = 'C', 'Грузовые автомобили (масса свыше 3,5 т)'
    #     С1 = 'C1', 'Легкие грузовики (масса 3,5–7,5 т)'
    #     СЕ = 'CE', 'Грузовики с прицепом'
    #     D = 'D', 'Автобусы (более 8 мест)'
    #     D1 = 'D1', 'Малые автобусы (8–16 мест)'
    #     DE = 'DE', 'Автобусы с прицепом'

    license_number = models.CharField(max_length=50)
    license_issue_date = models.DateField()
    license_expiry_date = models.DateField()

    medical_certificate_expiry = models.DateField(null=True, blank=True)
    work_start_date = models.DateField()

    lat = models.FloatField(null=True, blank=True, default=None)
    lng = models.FloatField(null=True, blank=True, default=None)

    def get_experience(self):
        from datetime import date
        return date.today().year - self.work_start_date.year
    def __str__(self):
        return f'{self.user.surname} {self.user.name}'
    
# грузчик
class Loader(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='loader_profile')
    # Максимальный поднимаемый вес
    max_weight_lift = models.IntegerField(default=50) 
    # Медицинские ограничения
    medical_restrictions = models.TextField(null=True, blank=True) 
    def __str__(self):
        return f'{self.user.surname} {self.user.name}'