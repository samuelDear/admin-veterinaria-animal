from django.contrib import admin
from .models import (
    Profiles,
    Notifications,
    Pets,
    Appointments,
    Recipes,
    Vaccinationstypes,
    Vaccinations,
    Treatmenttypes,
    Treatments
)

# Register your models here.
admin.site.register(Profiles)
admin.site.register(Notifications)
admin.site.register(Pets)
admin.site.register(Appointments)
admin.site.register(Recipes)
admin.site.register(Vaccinationstypes)
admin.site.register(Vaccinations)
admin.site.register(Treatmenttypes)
admin.site.register(Treatments)