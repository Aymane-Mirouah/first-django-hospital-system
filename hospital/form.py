from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    
    class Meta:
        model = Patient
        fields = ['nom','date_naissance','malade'] # or'__all__'
        widgets = {
            'nom':forms.TextInput(attrs={'class':'form-control mb-2'}),
            'date_naissance':forms.TextInput(attrs={'class':'form-control mb-3'})
        }