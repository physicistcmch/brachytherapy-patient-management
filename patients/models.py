from django.db import models


class Patient(models.Model):
    TREATMENT_CHOICES = [
        ('Applicator', 'Applicator'),
        ('Cylinder', 'Cylinder'),
    ]

    name = models.CharField(max_length=150)
    registration_id = models.CharField(max_length=50, unique=True)
    treatment_type = models.CharField(max_length=20, choices=TREATMENT_CHOICES)
    total_fraction = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.registration_id}"


class TreatmentSchedule(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='schedules')
    fraction_number = models.IntegerField()
    treatment_date = models.DateField()
    status = models.CharField(max_length=30, default='Scheduled')

    def __str__(self):
        return f"{self.patient.name} - Fraction {self.fraction_number}"