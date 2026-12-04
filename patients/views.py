from django.shortcuts import render,redirect,get_object_or_404
from .models import Patient
from .forms import Patientform
from django.db.models import Q
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required
def patient_list(request):
    query = request.GET.get('q', '')

    if query:
        patients = Patient.objects.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(phone__icontains=query)
        )
    else:
        patients = Patient.objects.all()

    return render(
        request,
        'patients/patient_list.html',
        {
            'patients': patients,
            'query': query
        }
    )

@login_required
def patient_create(request):
    if request.method=='POST':
        form=Patientform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patient_list')

    else:
        form = Patientform()     
    return render(
        request,
        'patients/patient_form.html',
        {'form': form}
    )

@login_required
def patient_update(request,pk):
    patient=get_object_or_404(Patient,pk=pk)
  
    if request.method == 'POST':
            form = Patientform(
             request.POST,
             instance=patient
             )

            if form.is_valid():
              form.save()
              return redirect('patient_list')

    else:
        form = Patientform(
            instance=patient
        )

    return render(
        request,
        'patients/patient_form.html',
        {'form': form}
    )

@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(
        Patient,
        pk=pk
    )

    if request.method == 'POST':
        patient.delete()
        return redirect('patient_list')

    return render(
        request,
        'patients/patient_confirm_delete.html',
        {'patient': patient}
    )