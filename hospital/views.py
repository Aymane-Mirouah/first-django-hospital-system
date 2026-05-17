from django.shortcuts import get_object_or_404, redirect, render
from .models import Patient
from faker import Faker
from .form import PatientForm

f = Faker()


def list_patients(request):

    """
    for i in range(10):
        Patient(None, f.name(), f.date(),).save()
    """

    patients = Patient.objects.all()

    return render(request, 'patients.html', {'patients':patients})
 





def create_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('patients')
    else:
        form = PatientForm()
        return render(request, 'create_patient.html', {'form':form})
    
    
def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.delete()
    return redirect('patients')


def update_patient(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)

        if form.is_valid():
            form.save()
            return redirect('patients')
    else:
        form = PatientForm(request.POST)
        return render(request, 'update_patient.html', {'form':form, 'patient':patient})
    

def home(request):
    return render(request, 'hospital/home.html')