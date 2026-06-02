from django.contrib import admin
from django.urls import path, include
from . import views 

urlpatterns = [
    path('', views.index),
    path('processed/', views.processed),
    path('completed/', views.completed),
    path('add/<int:id_mes>', views.add),
    path('delete/<int:order_id>', views.delete),
    path('edit/<int:order_id>', views.edit),
]
