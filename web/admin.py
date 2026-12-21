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

# Columnas customizables
class PetAdmin(admin.ModelAdmin):
    show_add_link = True
    list_display = ('name', 'birthdate', 'gender', 'sterilized', 'createdat')
    list_filter = ('name', 'createdat')
    
class ProfileAdmin(admin.ModelAdmin):
    show_add_link = True
    list_display = ('name', 'lastname', 'contactemail', 'createdat')

class AppointmentAdmin(admin.ModelAdmin):
    show_add_link = True
    list_display = ('scheduled', 'reason', 'createdat')
    
class RecipeAdmin(admin.ModelAdmin):
    show_add_link = True
    list_display = ('id', 'appointmentid', 'createdat')

class TreatmentAdmin(admin.ModelAdmin):
    show_add_link = True
    list_display = ('id', 'treatid', 'createdat')
    
class TreatmenttypeAdmin(admin.ModelAdmin):
    show_add_link = True
    list_display = ('name', 'createdat')
    
class VaccinationstypeAdmin(admin.ModelAdmin):
    show_add_link = True
    list_display = ('name', 'createdat')
    
class VaccinationAdmin(admin.ModelAdmin):
    show_add_link = True
    list_display = ('serial', 'vactype', 'createdat')

# Register your models here.
admin.site.register(Profile, ProfileAdmin)
admin.site.register(Notification)
admin.site.register(Pet, PetAdmin)
admin.site.register(Appointment, AppointmentAdmin)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(Vaccinationstype, VaccinationstypeAdmin)
admin.site.register(Vaccination, VaccinationAdmin)
admin.site.register(Treatmenttype, TreatmenttypeAdmin)
admin.site.register(Treatment, TreatmentAdmin)