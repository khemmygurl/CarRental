from django.urls import path
from . import api_views

urlpatterns = [
    path('bookings', api_views.bookings_list),
    path('bookings/<str:booking_id>', api_views.booking_detail),
    path('auth/login', api_views.login_view),
    path('auth/register', api_views.register_view),
    path('auth/logout', api_views.logout_view),
    path('auth/current-user', api_views.current_user_view),
    path('session/selected-car', api_views.selected_car_view),
]
