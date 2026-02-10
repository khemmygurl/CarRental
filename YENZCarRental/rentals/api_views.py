import json
import uuid
from django.http import JsonResponse, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from .models import Booking, Car

@csrf_exempt
def login_view(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    data = json.loads(request.body.decode())
    user = authenticate(request, username=data.get('email'), password=data.get('password'))
    if user is None:
        return JsonResponse({'error': 'Invalid credentials'}, status=400)
    login(request, user)
    profile = getattr(user, 'profile', None)
    return JsonResponse({'user': {'email': user.email, 'name': user.get_full_name() or user.username, 'role': getattr(profile, 'role', 'customer'), 'phone': getattr(profile, 'phone', '')}})

@csrf_exempt
def register_view(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    data = json.loads(request.body.decode())
    email = data.get('email')
    name = data.get('name')
    password = data.get('password')
    phone = data.get('phone')
    if not email or not password:
        return JsonResponse({'error': 'Missing fields'}, status=400)
    if User.objects.filter(username=email).exists():
        return JsonResponse({'error': 'User exists'}, status=400)
    user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
    # create simple profile if app installed
    try:
        user.profile.role = 'customer'
        user.profile.phone = phone
        user.profile.save()
    except Exception:
        pass
    return JsonResponse({'ok': True})

@csrf_exempt
def logout_view(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    logout(request)
    try:
        request.session.pop('selected_car', None)
    except Exception:
        pass
    return JsonResponse({'ok': True})

def current_user_view(request):
    if not request.user.is_authenticated:
        return JsonResponse(None, safe=False, status=204)
    user = request.user
    profile = getattr(user, 'profile', None)
    return JsonResponse({'email': user.email, 'name': user.get_full_name() or user.username, 'role': getattr(profile, 'role', 'customer'), 'phone': getattr(profile, 'phone', '')})

@csrf_exempt
def selected_car_view(request):
    if request.method == 'GET':
        return JsonResponse(request.session.get('selected_car', None), safe=False)
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode())
            request.session['selected_car'] = data
            return JsonResponse({'ok': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return HttpResponseNotAllowed(['GET', 'POST'])

@csrf_exempt
def bookings_list(request):
    if request.method == 'GET':
        items = []
        for bk in Booking.objects.all():
            items.append({
                'id': bk.id,
                'customer_email': bk.customer_email,
                'customer_name': bk.customer_name,
                'phone': bk.phone,
                'vehicle': bk.vehicle.name,
                'pickup_date': str(bk.pickup_date),
                'return_date': str(bk.return_date),
                'total_days': bk.total_days,
                'total_cost': float(bk.total_cost),
                'status': bk.status,
                'created_at': bk.created_at.isoformat()
            })
        return JsonResponse(items, safe=False)
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'Authentication required'}, status=401)
        data = json.loads(request.body.decode())
        car = get_object_or_404(Car, pk=data.get('vehicle_id'))
        bk = Booking.objects.create(
            id=str(uuid.uuid4())[:12],
            customer=request.user,
            customer_name=data.get('customer_name', request.user.get_full_name() or request.user.username),
            customer_email=request.user.email,
            phone=request.user.profile.phone if hasattr(request.user, 'profile') else '',
            vehicle=car,
            pickup_date=data.get('pickup_date'),
            return_date=data.get('return_date'),
            total_days=data.get('total_days'),
            total_cost=data.get('total_cost'),
            notes=data.get('notes','')
        )
        return JsonResponse({'booking': {'id': bk.id, 'vehicle': car.name}}, status=201)
    return HttpResponseNotAllowed(['GET','POST'])

@csrf_exempt
def booking_detail(request, booking_id):
    bk = get_object_or_404(Booking, pk=booking_id)
    if request.method == 'PUT':
        data = json.loads(request.body.decode())
        bk.status = data.get('status', bk.status)
        bk.save()
        return JsonResponse({'ok': True})
    if request.method == 'DELETE':
        bk.delete()
        return JsonResponse({'ok': True})
    return JsonResponse({'id': bk.id, 'status': bk.status, 'customer_email': bk.customer_email})
