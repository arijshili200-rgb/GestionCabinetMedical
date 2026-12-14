from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment

        fields = ['Appointment_date', 'reason', 'status']

        labels = {
            'Appointment_date': 'Date du rendez-vous',
            'reason': 'Motif',
            'status': 'Statut',
        }

        widgets = {
            'Appointment_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M'
            ),
            'reason': forms.Textarea(attrs={'rows': 4}),
            'status': forms.Select(
                choices=Appointment.Status.choices
            ),
        }