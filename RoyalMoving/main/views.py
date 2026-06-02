from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from mail.models import MailMessage
from .models import Vehicle
from .forms import VehicleForm
from users.models import Driver


@login_required
def index(request):
    messages = MailMessage.objects.all()
    return render(request, 'index.html', {'mes': messages})

@login_required
def equipment(request):
    vehicles = Vehicle.objects.all()
    return render(request, 'vehicles.html', {'vehicles': vehicles})

@login_required
def create_vehicle(request):
    if request.method == "GET":
        form = VehicleForm()
        return render(request, 'add_vehicle.html', {'form': form})
    else:
        form = VehicleForm(request.POST, request.FILES)
        if form.is_valid():
            vehicle = form.save()
        else:
            return render(request, 'add_vehicle.html', {'errors': form.errors, 'form': form})
        return redirect('/equipment/')

@login_required
def edit_vehicle(request, vehicle_id):
    try:
        vehicle = Vehicle.objects.get(id=vehicle_id)
    except Vehicle.DoesNotExist:
        return redirect('/equipment/')

    if request.method == "GET":
        form = VehicleForm(instance=vehicle)
        return render(request, 'edit_vehicle.html', {'form': form, 'vehicle': vehicle})
    else:
        form = VehicleForm(request.POST, request.FILES, instance=vehicle)
        if form.is_valid():
            vehicle = form.save()
        else:
            return render(request, 'edit_vehicle.html', {'errors': form.errors, 'form': form})
        return redirect('/equipment/')
    
@login_required
def delete_vehicle(request, vehicle_id):
    try:
        vehicle = Vehicle.objects.get(id=vehicle_id)
        vehicle.delete()
    except Vehicle.DoesNotExist:
        pass
    return redirect('/equipment/')

@login_required
def map(request):
    drivers = Driver.objects.filter(lat__isnull=False, lng__isnull=False)
    return render(request, 'map.html', {'drivers': drivers})
