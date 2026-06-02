from tracemalloc import start
from xmlrpc import client
from dotenv import load_dotenv
import os
from django.shortcuts import render, redirect
import openrouteservice
from staticmap import StaticMap, Line, CircleMarker
import requests
from datetime import date
from mail.models import MailMessage
from .models import Order
from .forms import OrderForm


# новые заказы
def index(request):
    orders = Order.objects.filter(status='new', deleted__isnull=True)
    return render(request, 'orders.html', {'orders': orders, 'status': 'news'})

# в обработке
def processed(request):
    orders = Order.objects.filter(status='in_progress', deleted__isnull=True)
    return render(request, 'orders.html', {'orders': orders, 'status': 'in_progress'})

# завершенные
def completed(request):
    orders = Order.objects.filter(status='completed', deleted__isnull=True)
    return render(request, 'orders.html', {'orders': orders, 'status': 'completed'})

def save_map(order):
    load_dotenv()
    API_KEY = os.getenv("ORS_API_KEY")
    client = openrouteservice.Client(key=API_KEY)
    start = (float(order.Address1_coordinates.split(',')[1]), float(order.Address1_coordinates.split(',')[0]))
    end = (float(order.Address2_coordinates.split(',')[1]), float(order.Address2_coordinates.split(',')[0]))

    route = client.directions(
        coordinates=[start, end],
        profile='driving-car',
        format='geojson'
    )

    coords = route['features'][0]['geometry']['coordinates']
    map = StaticMap(800, 600)
    # линия маршрута
    line = Line(coords, 'blue', 4)
    map.add_line(line)
    # маркеры
    map.add_marker(CircleMarker(start, 'green', 12))
    map.add_marker(CircleMarker(end, 'red', 12))
    
    image = map.render()
    image.save(f'media/maps/order_{order.id}.png')
    order.map = f'maps/order_{order.id}.png'
    order.save()
    
# создание заказа из письма
def add(request, id_mes):
    try:
        m = MailMessage.objects.get(id=id_mes)
    except MailMessage.DoesNotExist:
        message = 'Такого сообщения не существует'
        return render(request, 'add_order.html', {'error': message})
    
    if request.method == 'GET':
        data = {
            'Address1': m.Address1,
            'Address1_coordinates': f'{m.Address1_latitude},{m.Address1_longitude}',
            'Address2': m.Address2,
            'Address2_coordinates': f'{m.Address2_latitude},{m.Address2_longitude}',
            'MoveSize': m.MoveSize,
            'ChooseData': m.ChooseData,
            'YourName': m.YourName,
            'YourEmail': m.YourEmail,
            'PhoneNumber': m.PhoneNumber,
        }
        order = Order(**data)
        form = OrderForm(instance=order)
        return render(request, 'add_order.html', {'message': m, 'order': order, 'form': form})
    else:
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            order.map = m.map
            order.save()
            save_map(order)  

            if order.status == 'new':
                return redirect('/orders/')
            elif order.status == 'in_progress':
                return redirect('/orders/processed/')
            elif order.status == 'completed':
                return redirect('/orders/completed/')
            else:
                return redirect('/')
        else:
            return render(request, 'add_order.html', {'error': form.errors, 'message': m, 'form': form})
    #return render(request, 'add_order.html', {'message': m, 'order': order, 'form': form})

# удаление заказа
def delete(request, order_id):
    try:
        order = Order.objects.get(id=order_id)
        order.deleted = date.today()
        order.save()
    except Order.DoesNotExist:
        pass
    return redirect('/')

def edit(request, order_id):
    try:
        order = Order.objects.get(id=order_id)
    except Order.DoesNotExist:
        return redirect('/')
    
    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            order = form.save()
            save_map(order)
            order.save()
            if order.status == 'new':
                return redirect('/orders/')
            elif order.status == 'in_progress':
                return redirect('/orders/processed/')
            elif order.status == 'completed':
                return redirect('/orders/completed/')
            else:
                return redirect('/')
        else:
            return render(request, 'add_order.html', {'error': form.errors, 'order': order, 'form': form})
    else:
        form = OrderForm(instance=order)
    
    return render(request, 'add_order.html', {'form': form, 'order': order})