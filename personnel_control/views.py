from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count, Q
from django.utils import timezone
from datetime import date
from .models import Personnel, StatusChange
from .forms import StatusChangeForm, StatusChangeEditForm


@login_required
def dashboard(request):
    """Dashboard principal con resumen del día y movimientos"""
    hoy = date.today()
    
    # Obtener todos los cambios del día
    cambios_hoy = StatusChange.objects.filter(fecha=hoy).select_related('personal', 'registrado_por')
    
    # Calcular resumen por estado
    # Obtener el último estado de cada persona
    personal_list = Personnel.objects.all()
    resumen = {
        'disponible': 0,
        'mision': 0,
        'reposo': 0,
        'fin_semana': 0,
        'tiempo_disponibilidad': 0,
    }
    
    for person in personal_list:
        estado_actual = person.get_current_status_value()
        if estado_actual and estado_actual in resumen:
            resumen[estado_actual] += 1
    
    context = {
        'resumen': resumen,
        'cambios_hoy': cambios_hoy,
        'total_personal': personal_list.count(),
        'hoy': hoy,
    }
    
    return render(request, 'personnel_control/dashboard.html', context)


@login_required
def personnel_list(request):
    """Lista de todo el personal con su estado actual"""
    personal = Personnel.objects.all().order_by('nombre')
    
    context = {
        'personal_list': personal,
    }
    
    return render(request, 'personnel_control/personnel_list.html', context)


@login_required
def personnel_detail(request, pk):
    """Detalle de un miembro del personal con su historial completo"""
    person = get_object_or_404(Personnel, pk=pk)
    historial = StatusChange.objects.filter(personal=person).select_related('registrado_por')
    
    context = {
        'person': person,
        'historial': historial,
    }
    
    return render(request, 'personnel_control/personnel_detail.html', context)


@login_required
def register_status(request):
    """Registrar un nuevo cambio de estado"""
    if request.method == 'POST':
        form = StatusChangeForm(request.POST)
        if form.is_valid():
            cambio = form.save(commit=False)
            cambio.registrado_por = request.user
            cambio.save()
            messages.success(request, f'Estado registrado exitosamente para {cambio.personal.nombre}')
            return redirect('personnel_control:dashboard')
    else:
        form = StatusChangeForm()
    
    context = {
        'form': form,
    }
    
    return render(request, 'personnel_control/register_status.html', context)


@user_passes_test(lambda u: u.is_superuser)
def edit_status(request, pk):
    """Editar un cambio de estado existente (solo superusuarios)"""
    cambio = get_object_or_404(StatusChange, pk=pk)
    
    if request.method == 'POST':
        form = StatusChangeEditForm(request.POST, instance=cambio)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registro actualizado exitosamente')
            return redirect('personnel_control:dashboard')
    else:
        form = StatusChangeEditForm(instance=cambio)
    
    context = {
        'form': form,
        'cambio': cambio,
    }
    
    return render(request, 'personnel_control/edit_status.html', context)


@user_passes_test(lambda u: u.is_superuser)
def delete_status(request, pk):
    """Eliminar un cambio de estado (solo superusuarios)"""
    cambio = get_object_or_404(StatusChange, pk=pk)
    
    if request.method == 'POST':
        personal_nombre = cambio.personal.nombre
        cambio.delete()
        messages.success(request, f'Registro eliminado exitosamente para {personal_nombre}')
        return redirect('personnel_control:dashboard')
    
    context = {
        'cambio': cambio,
    }
    
    return render(request, 'personnel_control/confirm_delete.html', context)
