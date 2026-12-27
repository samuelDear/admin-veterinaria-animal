from django.contrib import admin
from .forms import PetAdminForm, ProfileAdminForm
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
    """
    Modulo administrativo para gestion de mascotas con un
    formulario personalizado para la carga de imagenes
    """
    form = PetAdminForm
    show_add_link = True
    list_display = ('name', 'birthdate', 'gender', 'sterilized', 'createdat')
    list_filter = ('name', 'createdat')

    def save_model(self, request, obj, form, change):
        """
        Funcion personalizada para el guardado del formulario y MANEJO de la imagen para
        no pedirle un base64 al usuario

        Args:
            request: Petición HTTP actual.
            obj (Pet): Instancia de la mascota a guardar.
            form (PetAdminForm): Formulario validado.
            change (bool): True si es edición, False si es creación.
        """
        if 'archivo' in request.FILES:
            archivo_subido = request.FILES['archivo']
            bytes_archivo = archivo_subido.read()
            obj.photo = base64.b64encode(bytes_archivo).decode('utf-8')
            obj.mimetype = archivo_subido.content_type
        super().save_model(request, obj, form, change)
    
class ProfileAdmin(admin.ModelAdmin):
    """
    Modulo administrativo para gestion de perfiles de usuarios registrados
    """
    form = ProfileAdminForm
    show_add_link = True
    list_display = ('name', 'lastname', 'contactemail', 'createdat')

    def save_model(self, request, obj, form, change):
        """Guarda el perfil codificando la foto de perfil subida a base64.

        Args:
            request (HttpRequest): Petición HTTP actual.
            obj (Profile): Instancia del perfil a guardar.
            form (ProfileAdminForm): Formulario validado.
            change (bool): True si es edición, False si es creación.
        """
        if 'archivo' in request.FILES:
            archivo_subido = request.FILES['archivo']
            bytes_archivo = archivo_subido.read()
            obj.profilepicture = base64.b64encode(bytes_archivo).decode('utf-8')
            obj.mimetype = archivo_subido.content_type
        super().save_model(request, obj, form, change)


class NotificationAdmin(admin.ModelAdmin):
    """
    Modulo administrativo para gestion de notificaciones de los usuarios
    """
    show_add_link = True
    list_display = ('userid', 'type', 'dsc', 'createdat')
    list_filter = ('type', 'createdat')

class AppointmentAdmin(admin.ModelAdmin):
    """
    Modulo administrativo para gestion de citas medicas
    """
    show_add_link = True
    list_display = ('scheduled', 'reason', 'createdat')
    
class RecipeAdmin(admin.ModelAdmin):
    """
    Modulo administrativo para gestion de recetas medicas
    """
    show_add_link = True
    list_display = ('id', 'appointmentid', 'createdat')

class TreatmentAdmin(admin.ModelAdmin):
    """
    Modulo administrativo para gestion de tratamientos
    """
    show_add_link = True
    list_display = ('id', 'treatid', 'createdat')
    
class TreatmenttypeAdmin(admin.ModelAdmin):
    """
    Modulo administrativo para gestionar los tipos de tratamientos del sistema
    """
    show_add_link = True
    list_display = ('name', 'createdat')
    
class VaccinationstypeAdmin(admin.ModelAdmin):
    """
    Modulo administrativo para gestionar los tipos de vacunas del sistema
    """
    show_add_link = True
    list_display = ('name', 'createdat')
    
class VaccinationAdmin(admin.ModelAdmin):
    """
    Modulo administrativo para la gestion de vacunas del sistema
    """
    show_add_link = True
    list_display = ('serial', 'vactype', 'createdat')

# Register your models here.
admin.site.register(Profile, ProfileAdmin)
admin.site.register(Notification, NotificationAdmin)
admin.site.register(Pet, PetAdmin)
admin.site.register(Appointment, AppointmentAdmin)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(Vaccinationstype, VaccinationstypeAdmin)
admin.site.register(Vaccination, VaccinationAdmin)
admin.site.register(Treatmenttype, TreatmenttypeAdmin)
admin.site.register(Treatment, TreatmentAdmin)