from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import get_user_model
from .models import User, Driver, Loader
from django import forms

class LoginUserForm(AuthenticationForm):
    class Meta:
        model = get_user_model()
        fields = ['username', 'password']

import re
from datetime import date
from django import forms
from .models import User


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'username',
            'password',
            'surname',
            'name',
            'patr',
            'date_of_birth',
            'passport_series',
            'passport_number',
            'passport_issue_date',
            'passport_issued_by',
            'inn',
            'phone',
            'hire_date',
            'termination_date',
            'photo',
            'role',
        ]

        labels = {
            'surname': 'Фамилия',
            'name': 'Имя',
            'patr': 'Отчество',
            'date_of_birth': 'Дата рождения',
            'passport_series': 'Серия паспорта',
            'passport_number': 'Номер паспорта',
            'passport_issue_date': 'Дата выдачи',
            'passport_issued_by': 'Кем выдан',
            'inn': 'ИНН',
            'phone': 'Телефон',
            'hire_date': 'Дата приема на работу',
            'termination_date': 'Дата увольнения',
            'photo': 'Фотография',
            'role': 'Роль',
        }

        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'passport_issue_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'hire_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'termination_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

    # -----------------------
    # Телефон
    # -----------------------
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

        if phone:
            phone = phone.strip()
            if not re.match(r'^\+?\d{10,15}$', phone):
                raise forms.ValidationError('Введите корректный номер телефона')

        return phone

    # -----------------------
    # Паспорт серия
    # -----------------------
    def clean_passport_series(self):
        series = self.cleaned_data.get('passport_series')

        if series and not re.match(r'^\d{4}$', series):
            raise forms.ValidationError('Серия паспорта должна содержать 4 цифры')

        return series

    # -----------------------
    # Паспорт номер
    # -----------------------
    def clean_passport_number(self):
        number = self.cleaned_data.get('passport_number')

        if number and not re.match(r'^\d{6}$', number):
            raise forms.ValidationError('Номер паспорта должен содержать 6 цифр')

        return number

    # -----------------------
    # ИНН
    # -----------------------
    def clean_inn(self):
        inn = self.cleaned_data.get('inn')

        if inn and not re.match(r'^\d{10}(\d{2})?$', inn):
            raise forms.ValidationError('ИНН должен содержать 10 или 12 цифр')

        return inn

    # -----------------------
    # Общая валидация дат
    # -----------------------
    def clean(self):
        cleaned_data = super().clean()

        birth_date = cleaned_data.get('date_of_birth')
        passport_date = cleaned_data.get('passport_issue_date')
        hire_date = cleaned_data.get('hire_date')
        termination_date = cleaned_data.get('termination_date')

        today = date.today()

        # Возраст (минимум 18)
        if birth_date:
            age = today.year - birth_date.year
            if age < 18:
                raise forms.ValidationError('Сотрудник должен быть старше 18 лет')

        # Паспорт не в будущем
        if passport_date and passport_date > today:
            raise forms.ValidationError('Дата выдачи паспорта не может быть в будущем')

        # Прием на работу
        if hire_date and hire_date > today:
            raise forms.ValidationError('Дата приема не может быть в будущем')

        # Увольнение раньше приема
        if hire_date and termination_date:
            if termination_date < hire_date:
                raise forms.ValidationError(
                    'Дата увольнения не может быть раньше даты приема'
                )

        return cleaned_data

class DriverForm(forms.ModelForm):
    class Meta:
        model = Driver
        exclude = ['user']

        widgets = {
            'license_issue_date': forms.DateInput(attrs={'type': 'date'}),
            'license_expiry_date': forms.DateInput(attrs={'type': 'date'}),
            'medical_certificate_expiry': forms.DateInput(attrs={'type': 'date'}),
            'categories': forms.CheckboxSelectMultiple(),
            'work_start_date': forms.DateInput(attrs={'type': 'date'}),
        }

class LoaderForm(forms.ModelForm):
    class Meta:
        model = Loader
        exclude = ['user']