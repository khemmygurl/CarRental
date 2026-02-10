from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, 'index.html')

def login_view(request):
    return render(request, 'login.html')

def signup_view(request):
    return render(request, 'signup.html')

def browse_view(request):
    return render(request, 'browse.html')

@login_required(login_url='/login/')
def booking_view(request):
    return render(request, 'booking.html')

@login_required(login_url='/login/')
def customer_view(request):
    return render(request, 'customer.html')

@login_required(login_url='/login/')
def admin_view(request):
    return render(request, 'admin.html')

@login_required(login_url='/login/')
def maintenance_view(request):
    return render(request, 'maintenance.html')
