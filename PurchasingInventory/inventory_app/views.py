# inventory_app/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import *
from datetime import datetime
from django.db.models import Sum, F
from django.contrib import messages
from django.contrib.auth import get_user_model

# 1. PUBLIC HOMEPAGE VIEW (accessible to everyone)
def home(request):
    """
    Renders the main public landing page.
    If the user is logged in, they see dashboard links.
    If not, they see login/register links.
    """
    context = {
        'title': 'Welcome to Inventory Manager',
        'is_authenticated': request.user.is_authenticated
    }
    # IMPORTANT: The home view must render the home.html template
    return render(request, 'home/landingpage.html', context)


# 2. USER REGISTRATION VIEW
def register(request):
    """Handles user registration."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        
        if form.is_valid():
            user = form.save()
            login(request, user)
            
            # Redirect to the homepage after successful registration
            return redirect('home') 
    else:
        form = UserCreationForm()
        
    context = {'form': form}
    
    return render(request, 'registration/register.html', context)
    
    
# 3. USER DASHBOARD VIEW (Requires login)
# This is a good place to put logic that only logged-in users should see,
# like a summary of stock or recent purchases.
@login_required
def dashboard(request):
    """Renders the private dashboard page after login."""
    context = {
        'title': 'Inventory Dashboard',
        'welcome_message': f'Welcome, {request.user.username}!'
    }
    # You might want to create a separate dashboard.html template later
    return render(request, 'home/dashboard.html', context)



@login_required
def inventory_dashboard(request):
    # Fetching the Stock data is crucial for the alerts
    all_products = Product.objects.all()
    
    # 1. Key Metrics Calculation
    total_products = all_products.count()
    
    # Needs reorder: Products where current stock is <= reorder level
    low_stock_items = all_products.filter(
        stock__current_stock__lte=F('reorder_level')
    ).select_related('stock') # Optimize with select_related

    low_stock_count = low_stock_items.count()
    
    # Pending Purchases (Goods Received = False)
    pending_purchases = Purchase.objects.filter(is_received=False).count()
    
    # Total Stock Value (Placeholder for complex calculation)
    # total_value = Stock.objects.aggregate(Sum(F('current_stock') * F('product__latest_unit_price')))
    # NOTE: You need a field like 'latest_unit_price' on Product, or a more complex query
    # For now, we use a placeholder value in the template.

    context = {
        'total_products': total_products,
        'low_stock_count': low_stock_count,
        'pending_purchases': pending_purchases,
        'low_stock_items': low_stock_items,
        'current_time': datetime.now(),
        # 'total_value': total_value, # Add this when calculation is implemented
    }
    return render(request, 'home/dashboard.html', context)

User = get_user_model() 

@login_required
def profile_edit(request):
    # In a real app, you would use a form here, e.g., UserChangeForm or a custom form.
    # For simplicity, this placeholder only renders the template.

    if request.method == 'POST':
        # --- Handle POST request (Form Submission) ---
        user = request.user
        
        # NOTE: Using raw POST data is unsafe in production. Always use Django Forms.
        new_username = request.POST.get('username')
        new_first_name = request.POST.get('first_name')
        # Handle file upload here (profile_picture)

        if new_username:
             # Basic update logic (replace with Form.save() in a real app)
            user.username = new_username
        if new_first_name:
            user.first_name = new_first_name
        
        user.save()
        messages.success(request, 'Your profile was updated successfully!')
        return redirect('profile_edit') 

    # --- Handle GET request (Render Form) ---
    context = {}
    return render(request, 'home/profile_edit.html', context)

def fuel_slip_list(request):
    # Fetch all slips, showing the highest slip number first
    slips = FuelSlip.objects.all().order_by('-slip_number')
    return render(request, 'fuel/fuel_slip_list.html', {
        'slips': slips
    })

def fuel_slip_print(request, pk):
    slip = get_object_or_404(FuelSlip, pk=pk)
    # We pass the slip once, but we will loop 3 times in HTML to create the 3 copies
    return render(request, 'fuel/fuel_slip_print.html', {
        'slip': slip,
        'copies': ['ORIGINAL', 'DIDDING', 'ESPER'] # Names for the blue boxes
    })

# views.py
from .forms import FuelSlipForm

def fuel_slip_create(request):
    if request.method == "POST":
        form = FuelSlipForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fuel_slip_list')
    else:
        # Logic to find the next slip number
        last_slip = FuelSlip.objects.all().order_by('slip_number').last()
        next_num = (last_slip.slip_number + 1) if last_slip else 2640
        
        # Pre-fill the form with next_num and default price
        form = FuelSlipForm(initial={'slip_number': next_num, 'unit_price': 65.00})
        
    return render(request, 'fuel/fuel_slip_form.html', {'form': form})

def fuel_slip_delete(request, pk):
    slip = get_object_or_404(FuelSlip, pk=pk)
    if request.method == 'POST':
        slip.delete()
        return redirect('fuel_slip_list')
    return redirect('fuel_slip_list')