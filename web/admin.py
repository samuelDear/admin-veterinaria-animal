from django.contrib import admin
from .forms import PetAdminForm
import base64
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
    form = PetAdminForm
    show_add_link = True
    list_display = ('name', 'birthdate', 'gender', 'sterilized', 'createdat')
    list_filter = ('name', 'createdat')

    def save_model(self, request, obj, form, change):
        if 'archivo' in request.FILES:
            archivo_subido = request.FILES['archivo']
            bytes_archivo = archivo_subido.read()
            obj.photo = base64.b64encode(bytes_archivo).decode('utf-8')
            obj.mimetype = archivo_subido.content_type
        super().save_model(request, obj, form, change)
    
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