from django.contrib import admin
from .models import Product, Supplier, Purchase, PurchaseItem, Stock, Driver, FuelSlip

@admin.register(FuelSlip)
class FuelSlipAdmin(admin.ModelAdmin):
    # This controls which columns appear in the list view
    list_display = ('slip_number', 'date', 'driver_name', 'plate_number', 'quantity', 'get_total')
    
    # Adds a sidebar filter to quickly find slips by date or driver
    list_filter = ('date', 'driver')
    
    # Adds a search bar for slip numbers and names
    search_fields = ('slip_number', 'driver__name')

    # Helper methods to show related data in the list
    def driver_name(self, obj):
        return obj.driver.name
    
    def plate_number(self, obj):
        return obj.driver.plate_number

    def get_total(self, obj):
        return f"₱{obj.total_remarks():,.2f}"
    get_total.short_description = 'Total Amount'

# For Driver, it's helpful to see the name and plate together
@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('name', 'plate_number')

# Keep the others as simple registers for now
admin.site.register(Product)
admin.site.register(Supplier)
admin.site.register(Purchase)
admin.site.register(PurchaseItem)
admin.site.register(Stock)