
from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import CreateView, ListView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

from AccountApp.models import Specialty, Patient
from AppointmentApp.models import Appointment
from django.views.generic.edit import UpdateView

from django.views.generic.edit import DeleteView
from AppointmentApp.forms import AppointmentForm


def home(request, username):
    return HttpResponse(f"Hello {username}")


def detailSpeciality(request, id):
    try:
        speciality = Specialty.objects.get(id=id)
        list_doc = speciality.doctors.all()

    except Specialty.DoesNotExist:
        return HttpResponse("Specialty not found", status=404)

    return render(
        request,
        'account/detail.html',
        {
            'spec': speciality,
            'doctors': list_doc
        }
    )


class listSpecialities(ListView):
    model = Specialty
    template_name = 'account/list.html'
    context_object_name = 'specialities'


class AddSpecialityView(CreateView):
    model = Specialty
    fields = '__all__'
    template_name = 'account/form.html'
    success_url = reverse_lazy('listSpecialities')


class ListPatientView(ListView):
    model = Patient
    template_name = 'account/listPatients.html'
    context_object_name = 'patients'


class ListMyAppointmentsView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'account/myAppointments.html'
    context_object_name = 'appointments'
    login_url = '/admin/login/'

    def get_queryset(self):
        return Appointment.objects.filter(
            patient=self.request.user
        )

def mesRDV(request, id):
    try:
        patient = Patient.objects.get(id=id)

        rdvs = Appointment.objects.filter(
            Patient_id=patient.id
        )

    except Patient.DoesNotExist:
        return HttpResponse("Patient not found", status=404)

    return render(
        request,
        'account/mesRDV.html',
        {
            'patient': patient,
            'rdvs': rdvs
        }
    )
class UpdateRDVView(UpdateView):
    model = Appointment
    #fields = '__all__'
    form_class = AppointmentForm
    template_name = 'account/updateRDV.html'
    success_url = reverse_lazy('listPatients')
    def getSuccess_url(self):
        return reverse_lazy('mesRDV', args=[self.object.Patient_id])
class DeleteRDVView(DeleteView):
    model = Appointment
    template_name = 'account/deleteRDV.html'

    def get_success_url(self):
        return reverse_lazy('mesRDV', args=[self.object.Patient_id]) 
       