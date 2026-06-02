from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.http import HttpResponse
from django.contrib.auth.views import LoginView
#from django.contrib.auth.forms import AuthenticationForm
from users.forms import LoginUserForm
from django.contrib.auth import logout
from .models import User, Driver, Loader, LicenseCategory
from .forms import UserForm, DriverForm, LoaderForm

 
def logout_user(request):
    logout(request)
    #return reverse_lazy('home')
    return redirect('home')

class LoginUser(LoginView):
    form_class = LoginUserForm
    template_name = 'login.html'
    extra_context = {'title': "Авторизация"}
    def get_success_url(self):
        return reverse_lazy('home')
    
def users(request):
    users = User.objects.all()
    print(users)
    return render(request, 'users.html', {'users': users})

def create_user(request):
    if request.method == "GET":
        return render(request, 'add_user.html', {'action': 'add', 'user': None})
    else:
        user_form = UserForm(request.POST, request.FILES)
        if user_form.is_valid():
            user = user_form.save(commit=False)
            if user.role == 'admin' or user.role == 'manager':
                user.set_password(user_form.cleaned_data['password'])
                user.save()
            elif user.role == 'driver':
                license_number = request.POST.get('license_number')
                license_issue_date = request.POST.get('license_issue_date')
                license_expiry_date = request.POST.get('license_expiry_date')
                work_start_date = request.POST.get('work_start_date')
                driver = Driver()
                driver.license_number = license_number
                driver.license_issue_date = license_issue_date
                driver.license_expiry_date = license_expiry_date
                driver.work_start_date = work_start_date
                driver.user = user
                user.set_password(user_form.cleaned_data['password'])
                user.save()
                driver.save() 

                for category in LicenseCategory.objects.values_list('code', flat=True):
                    if request.POST.get(category) is not None:
                        c = LicenseCategory.objects.get(code=category)
                        driver.categories.add(c)
                driver.save() 
            elif user.role == 'loader':
                loader = Loader()
                loader.max_weight_lift = request.POST.get('max_weight_lift')
                loader.medical_restrictions = request.POST.get('medical_restrictions')
                loader.user = user
                user.set_password(user_form.cleaned_data['password'])
                user.save()
                loader.save() 
        else:
            return render(request, 'add_user.html', {'errors': user_form.errors, 'action': 'add'})
        return redirect('/users/')
    
def edit_user(request, id_user):
    user = None
    driver = None
    loader = None
    message = None
    try:
        user = User.objects.get(id=id_user)
        if user.role == 'driver':
            driver = Driver.objects.get(user=user)
        elif user.role == 'loader':
            loader = Loader.objects.get(user=user)
    except User.DoesNotExist:
        message = 'Такого пользователя не существует'
        return render(request, 'add_user.html', {'user': user, 'message': message})
    if request.method == "GET":
        form = UserForm(instance=user)
        categories = driver.categories.all().values_list('code', flat=True) if driver is not None else None
        return render(request, 'add_user.html', {'form': form, 'user': user, 'driver': driver, 'loader': loader, 'message': message, 'categories': categories, 'action': 'edit'})

    else:
        form = UserForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            user = form.save(commit=False)
            if user.role == 'admin' or user.role == 'manager':
                user.save()
            elif user.role == 'driver':
                license_number = request.POST.get('license_number')
                license_issue_date = request.POST.get('license_issue_date')
                license_expiry_date = request.POST.get('license_expiry_date')
                work_start_date = request.POST.get('work_start_date')
                driver = Driver.objects.get(user=user)
                driver.license_number = license_number
                driver.license_issue_date = license_issue_date
                driver.license_expiry_date = license_expiry_date
                driver.work_start_date = work_start_date
                user.save()
                driver.save() 

                for category in LicenseCategory.objects.values_list('code', flat=True):
                    if request.POST.get(category) is not None:
                        c = LicenseCategory.objects.get(code=category)
                        driver.categories.add(c)
                    else:
                        c = LicenseCategory.objects.get(code=category)
                        driver.categories.remove(c)
                driver.save() 
            elif user.role == 'loader':
                loader = Loader.objects.get(user=user)
                loader.max_weight_lift = request.POST.get('max_weight_lift')
                loader.medical_restrictions = request.POST.get('medical_restrictions')
                user.save()
                loader.save() 
        else:
            return render(request, 'add_user.html', {'errors': form.errors, 'form': form, 'user': user, 'action': 'edit'})
        return redirect('/users/')


def delete_user(request, id_user):
    try:
        user = User.objects.get(id=id_user)
        user.delete()
    except User.DoesNotExist:
        pass
    return redirect('/users/')
