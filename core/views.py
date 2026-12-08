from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.utils import timezone
from .models import Service, Booking
from .forms import SignUpForm

def service_list(request):
    services = Service.objects.all()
    return render(request, 'core/service_list.html', {'services': services})

@login_required
def create_booking(request, service_id):
    service = Service.objects.get(id=service_id)
    if request.method == 'POST':
        Booking.objects.create(user=request.user, service=service, booking_date=timezone.now())
        return redirect('service_list')
    return render(request, 'core/create_booking.html', {'service': service})

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('service_list')
    else:
        form = SignUpForm()
    return render(request, 'core/signup.html', {'form': form})