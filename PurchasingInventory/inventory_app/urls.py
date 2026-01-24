# inventory_app/urls.py

from django.urls import path
from . import views # We will create views later
from django.contrib.auth import views as auth_views

# The variable name MUST be urlpatterns (lowercase)
urlpatterns = [
    path('', views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('register/', views.register, name='register'), # <--- Change the path here
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/', views.inventory_dashboard, name='inventory_dashboard'),
    # path('purchase/create/<int:product_id>/', views, name='create_purchase_order'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('fuel-slips/', views.fuel_slip_list, name='fuel_slip_list'),
    path('fuel-slip/<int:pk>/print/', views.fuel_slip_print, name='fuel_slip_print'),
    path('fuel-slips/new/', views.fuel_slip_create, name='fuel_slip_create'),
    path('fuel-slip/<int:pk>/delete/', views.fuel_slip_delete, name='fuel_slip_delete'),
]