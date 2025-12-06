from django.urls import path
from . import views

app_name = 'personnel_control'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('personal/', views.personnel_list, name='personnel_list'),
    path('personal/<int:pk>/', views.personnel_detail, name='personnel_detail'),
    path('registrar-estado/', views.register_status, name='register_status'),
    path('editar-estado/<int:pk>/', views.edit_status, name='edit_status'),
    path('eliminar-estado/<int:pk>/', views.delete_status, name='delete_status'),
]
