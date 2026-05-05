from django import forms
from .models import Patient


class PatientForm(forms.ModelForm):
    start_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        }),
        label="Preferred Start Date"
    )

    class Meta:
        model = Patient
        fields = ['name', 'registration_id', 'treatment_type', 'total_fraction']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'registration_id': forms.TextInput(attrs={'class': 'form-control'}),
            'treatment_type': forms.Select(attrs={'class': 'form-control'}),
            'total_fraction': forms.NumberInput(attrs={'class': 'form-control'}),
        }