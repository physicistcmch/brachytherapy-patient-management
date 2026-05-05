from django.shortcuts import render, redirect
from django.db.models import Count, Q

from .forms import PatientForm
from .models import Patient, TreatmentSchedule
from .scheduler import generate_treatment_dates, MAX_PATIENTS_PER_DAY


def home(request):
    patients = Patient.objects.all().order_by('-created_at')
    schedules = TreatmentSchedule.objects.all().order_by('treatment_date')

    date_counts = (
        TreatmentSchedule.objects
        .values('treatment_date')
        .annotate(
            total=Count('id'),
            applicator_count=Count('id', filter=Q(patient__treatment_type='Applicator')),
            cylinder_count=Count('id', filter=Q(patient__treatment_type='Cylinder')),
        )
        .order_by('treatment_date')
    )

    return render(request, 'patients/home.html', {
        'patients': patients,
        'schedules': schedules,
        'date_counts': date_counts,
        'max_patients': MAX_PATIENTS_PER_DAY,
    })


def add_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)

        if form.is_valid():
            patient = form.save()

            start_date = form.cleaned_data.get('start_date')

            dates = generate_treatment_dates(
                patient.treatment_type,
                start_date=start_date
            )

            for index, treatment_date in enumerate(dates, start=1):
                TreatmentSchedule.objects.create(
                    patient=patient,
                    fraction_number=index,
                    treatment_date=treatment_date
                )

            return redirect('home')
    else:
        form = PatientForm()

    return render(request, 'patients/add_patient.html', {
        'form': form,
    })