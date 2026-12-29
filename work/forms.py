from django import forms
from .models import Machine, Rate, Farmer

class MachineForm(forms.ModelForm):
    class Meta:
        model = Machine
        fields = ['machine_kind', 'reg_number',]

class RateForm(forms.ModelForm):
    class Meta:
        model = Rate
        fields = ['machine_kind', 'work_name', 'rate_per_hour',]

class FarmerForm(forms.ModelForm):
    class Meta:
        model = Farmer
        fields = ['name', 'phone', 'village', 'notes',]