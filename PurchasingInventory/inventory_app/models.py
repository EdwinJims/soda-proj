from django.db import models
# Import the default User model
from django.contrib.auth.models import User
from django.utils import timezone


# --- 1. Product Management ---
# The item being managed in the inventory.
class Product(models.Model):
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)
    sku = models.CharField(max_length=50, unique=True, verbose_name="Stock Keeping Unit")
    reorder_level = models.IntegerField(default=10, help_text="Minimum stock level before reordering.")

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']

# --- 2. Supplier Management ---
# The external company/person from whom products are purchased.
class Supplier(models.Model):
    name = models.CharField(max_length=200, unique=True)
    contact_name = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']

# --- 3. Purchasing Transaction ---
# A record of a completed purchase order/invoice.
class Purchase(models.Model):
    # Link to the person who recorded this purchase
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='purchases_recorded')
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT) # Protect supplier from accidental deletion
    purchase_date = models.DateTimeField(auto_now_add=True)
    invoice_number = models.CharField(max_length=100, unique=True, blank=True, null=True)
    is_received = models.BooleanField(default=False, verbose_name="Goods Received")

    def __str__(self):
        return f"PO-{self.id} on {self.purchase_date.strftime('%Y-%m-%d')}"
    
    class Meta:
        ordering = ['-purchase_date']

# --- 4. Items within the Purchase Transaction ---
# This holds the details for each product bought in a single Purchase.
class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def line_total(self):
        # Calculation for the total cost of this item line
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.quantity} x {self.product.name} in PO-{self.purchase.id}"
    
    class Meta:
        # Ensures that one purchase doesn't have the same product listed twice.
        unique_together = ('purchase', 'product') 

# --- 5. Current Stock Level ---
# A record to track the current quantity of a specific product in inventory.
class Stock(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, primary_key=True)
    current_stock = models.IntegerField(default=0)
    last_updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='stock_updates')
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.product.name}: {self.current_stock} units"
    
    class Meta:
        verbose_name_plural = "Stock Levels"

class Driver(models.Model):
    name = models.CharField(max_length=100)
    plate_number = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} ({self.plate_number})"

class FuelSlip(models.Model):
    # Change editable to True so it shows up in forms
    slip_number = models.IntegerField(unique=True, editable=True) 
    date = models.DateField(default=timezone.now)
    article = models.CharField(max_length=100, default="FUELSAVE DIESEL")
    quantity = models.IntegerField()
    unit = models.CharField(max_length=10, default="L")
    # Added this field so you can type a different plate if needed
    plate_number = models.CharField(max_length=20, blank=True) 
    # Default set to 65
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=65.00)
    
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    
    def total_remarks(self):
        return self.quantity * self.unit_price

    def save(self, *args, **kwargs):
        if not self.slip_number:
            last_slip = FuelSlip.objects.all().order_by('slip_number').last()
            self.slip_number = (last_slip.slip_number + 1) if last_slip else 2640
        super().save(*args, **kwargs)