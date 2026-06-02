from django.contrib import admin
from django.urls import path, include
from django.conf import settings # new
from django.conf.urls.static import static # new
from orders import views as order
#from mail import views as mail
from main import views as main
#from users import views as users

urlpatterns = [
    
    path('', main.index, name='home'),
    path('messages/', include('mail.urls')),
    path('orders/', include('orders.urls')),
    path('users/', include('users.urls', namespace="users")),
    path('equipment/', main.equipment),
    path('add_vehicle/', main.create_vehicle),
    path('vehicle/info/<int:vehicle_id>/', main.edit_vehicle),
    path('vehicle/delete/<int:vehicle_id>/', main.delete_vehicle),
    path('map/', main.map, name='map'),
]

if settings.DEBUG: # new
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)