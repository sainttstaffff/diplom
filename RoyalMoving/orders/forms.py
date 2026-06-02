from django import forms
from .models import Order
 
class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = '__all__'
        exclude = ['deleted', 'map']
        labels = {
            'Address1': 'Откуда',
            'Address2': 'Куда',
            'MoveSize': 'Размер',
            'YourName': 'Имя',
            'YourEmail': 'Почта',
            'PhoneNumber': 'Телефон',
            'driver': 'Водитель',
            'vehicle': 'Автомобиль',
            'ChooseData': 'Дата',
            'status': 'Статус',
        }
        widgets = {
            'ChooseData': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'YourEmail': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'you@example.com'
            }),
            'PhoneNumber': forms.TextInput(attrs={
                #'type': 'tel',
                'class': 'form-control',
                'placeholder': '+1234567890'
            })
        }