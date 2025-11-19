from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from datetime import timedelta
from .models import Sala, Reserva
from .forms import ReservaForm
from django.contrib import messages
from django.db.models import Q 

def sala_list(request):
    salas = Sala.objects.filter(habilitada=True)
    reservas_activas = Reserva.objects.filter(fecha_fin__gt=timezone.now()).select_related('sala')
    salas_data = []
    for sala in salas:
        disponible = sala.esta_disponible()
        reserva_activa = reservas_activas.filter(sala=sala).first()
        salas_data.append({
            'sala': sala,
            'disponible': disponible,
            'reserva_form': ReservaForm(),
            'reserva_activa': reserva_activa
        })
    
    context = {
        'salas_data': salas_data,
        'now': timezone.now(),
    }
    return render(request, 'miApp/sala_list.html', context)


def reservar_sala(request, sala_id):
    """Maneja la lógica de reserva de una sala específica usando ModelForm."""
    sala = get_object_or_404(Sala, pk=sala_id, habilitada=True)
    now = timezone.now()
    
    if request.method == 'POST':
        form = ReservaForm(request.POST) 
        
        if form.is_valid():
            fecha_inicio_nueva = now
            fecha_fin_nueva = now + timedelta(hours=2)

            solapamiento = Reserva.objects.filter(
                Q(fecha_inicio__lt=fecha_fin_nueva) & Q(fecha_fin__gt=fecha_inicio_nueva),
                sala=sala
            ).exists()
            
            if solapamiento:
                messages.error(request, f'ERROR: La sala "{sala.nombre}" ya está reservada para el horario seleccionado o está ocupada.')
                return redirect('sala_list')
            reserva = form.save(commit=False)
            reserva.sala = sala
            reserva.fecha_inicio = fecha_inicio_nueva
            reserva.fecha_fin = fecha_fin_nueva 
            try:
                reserva.save()
                messages.success(request, f'ÉXITO: ¡Sala "{sala.nombre}" reservada por 2 horas ({fecha_inicio_nueva.strftime("%H:%M")} a {fecha_fin_nueva.strftime("%H:%M")})!')
            except Exception as e:
                messages.error(request, f"Ocurrió un error inesperado al guardar la reserva: {e}")
            return redirect('sala_list')
        
        else:
            error_msg = form.errors.get('rut_persona', [''])[0]
            messages.error(request, f'ERROR en el formulario. Por favor, revisa tu RUT. {error_msg}')
            return redirect('sala_list') 
    return redirect('sala_list')

def sala_detail(request, sala_id):
    sala = get_object_or_404(Sala, pk=sala_id)
    reserva_activa = Reserva.objects.filter(
        sala=sala,
        fecha_fin__gt=timezone.now()
    ).order_by('-fecha_fin').first()
    
    context = {
        'sala': sala,
        'reserva_activa': reserva_activa,
    }
    return render(request, 'miApp/sala_detail.html', context)