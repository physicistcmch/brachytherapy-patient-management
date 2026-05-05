from django.contrib import admin
from .models import Patient, TreatmentSchedule


admin.site.register(Patient)
admin.site.register(TreatmentSchedule)
# Register your models here.

# Change admin panel title
admin.site.site_header = "Admin Panel"
admin.site.site_title = "Admin Panel"
admin.site.index_title = "Welcome to Admin Panel, Department of Radiotherapy, Chittagong Medical College Hospital"