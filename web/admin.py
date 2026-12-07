from django.contrib import admin
from .models import (
    Profile,
    Notification,
    Pet,
    Appointment,
    Recipe,
    Vaccinationstype,
    Vaccination,
    Treatmenttype,
    Treatment
)

# Register your models here.
admin.site.register(Profile)
admin.site.register(Notification)
admin.site.register(Pet)
admin.site.register(Appointment)
admin.site.register(Recipe)
admin.site.register(Vaccinationstype)
admin.site.register(Vaccination)
admin.site.register(Treatmenttype)
admin.site.register(Treatment)