from django.urls import path
from . import views

urlpatterns = [
    path('', views.libro_list, name='libro_list'),              
    path('nuevo/', views.libro_create, name='libro_create'),      
    path('editar/<int:pk>/', views.libro_update, name='libro_update'), 
    path('eliminar/<int:pk>/', views.libro_delete, name='libro_delete'), 
]
