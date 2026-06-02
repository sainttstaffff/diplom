from django import forms
from .models import Vehicle
 
class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ['brand', 'model', 'registration_number', 'vin', 'max_load_kg', 'volume_m3', 'manufacture_year', 
                  'is_active', 'tachograph_card_number', 'tachograph_expiry_date']
        labels = {
            'brand': 'Бренд',
            'model': 'Модель',
            'registration_number': 'Рег. номер',
            'vin': 'VIN',
            'max_load_kg': 'Грузоподъемность (кг)',
            'volume_m3': 'Объем кузова (м.куб.)',
            'manufacture_year': 'Год выпуска',
            'is_active': 'Исправен',
            'tachograph_card_number': 'Номер тахографа',
            'tachograph_expiry_date': 'Дата проверки тахографа',
            # 'driver': 'Водитель',
        }
        widgets = {
            'max_load_kg': forms.DateInput(attrs={'type': 'number', 'class': 'form-control'}),
            'volume_m3': forms.DateInput(attrs={'type': 'number', 'class': 'form-control'}),
            'manufacture_year': forms.DateInput(attrs={'type': 'number', 'step': "0.1", 'class': 'form-control'}),
            'tachograph_expiry_date': forms.DateInput(format='%d-%m-%Y',attrs={'type': 'date', 'class': 'form-control'}),
        }
      