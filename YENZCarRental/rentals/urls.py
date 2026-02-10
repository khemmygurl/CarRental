from django.urls import path
from . import views

app_name = 'rentals'

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('browse/', views.browse_view, name='browse'),
    path('booking/', views.booking_view, name='booking'),
    path('customer/', views.customer_view, name='customer'),
    path('admin/', views.admin_view, name='admin'),
    path('maintenance/', views.maintenance_view, name='maintenance'),
]
