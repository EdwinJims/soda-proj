from django import forms
from .models import FuelSlip

class FuelSlipForm(forms.ModelForm):
    class Meta:
        model = FuelSlip
        fields = ['slip_number', 'date', 'driver', 'plate_number', 'article', 'quantity', 'unit', 'unit_price']
        widgets = {
            'slip_number': forms.NumberInput(attrs={'class': 'w-full rounded-lg border-gray-300 bg-gray-50'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'w-full rounded-lg border-gray-300'}),
            'driver': forms.Select(attrs={'class': 'w-full rounded-lg border-gray-300', 'id': 'id_driver'}),
            'plate_number': forms.TextInput(attrs={'class': 'w-full rounded-lg border-gray-300', 'id': 'id_plate_number'}),
            'article': forms.TextInput(attrs={'class': 'w-full rounded-lg border-gray-300'}),
            'quantity': forms.NumberInput(attrs={'class': 'w-full rounded-lg border-gray-300'}),
            'unit': forms.TextInput(attrs={'class': 'w-full rounded-lg border-gray-300'}),
            'unit_price': forms.NumberInput(attrs={'class': 'w-full rounded-lg border-gray-300'}),
        }