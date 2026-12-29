from django import forms
from django.contrib.auth.models import User, Group
from unfold.widgets import UnfoldAdminFileFieldWidget
from .models import Pet, Appointment, Vaccinationstype, Treatmenttype, Profile, Vaccination, Treatment, Recipe

import datetime

# Widgets
class PasswordInput(forms.PasswordInput):
    """
    Componente reutilizable para campos de tipo password
    con funcionalidad para mostrar u ocultar el texto
    cambiando el tipo del input entre "text" y "password"
    """
    template_name = 'widgets/passwordInput.html'


class LoginUsuarioForm(forms.Form):
    """
    Formulario para inicio de sesion de usuarios que posean un registro valido
    """
    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    password = forms.CharField(
        label = "Contraseña",
        max_length = 254,
        required = True,
        widget = PasswordInput(attrs={
            'placeholder': '*******',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    
class RegisterUserForm(forms.Form):
    """
    Formulario para el registro de nuevos usuarios clientes
    """
    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    username = forms.CharField(
        label = "Username",
        max_length = 128,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. nomape123',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[0-9]/g, '')",
        })
    )
    lastname = forms.CharField(
        label = "Apellidos",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[0-9]/g, '')",
        })
    )
    phone = forms.CharField(
        label = "Teléfono",
        max_length = 64,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[^0-9]/g, '')",
        })
    )
    address = forms.CharField(
        label = "Dirección",
        max_length = 500,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese una dirección',
        })
    )
    pwd = forms.CharField(
        label = "Contraseña",
        max_length = 254,
        required = True,
        widget = PasswordInput(attrs={
            'placeholder': '*******',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    repwd = forms.CharField(
        label = "Confirmar Contraseña",
        max_length = 254,
        required = True,
       widget = PasswordInput(attrs={
            'placeholder': '*******',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
       })
    )
class ForgotForm(forms.Form):
    """
    Formulario para recuperar la clave
    """
    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    
class ChangeForm(forms.Form):
    """
    Formulario para cambio de claves
    """
    pwd = forms.CharField(
        label = "Contraseña",
        max_length = 254,
        required = True,
        widget = PasswordInput(attrs={
            'placeholder': '*******',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    repwd = forms.CharField(
        label = "Confirmar Contraseña",
        max_length = 254,
        required = True,
       widget = PasswordInput(attrs={
            'placeholder': '*******',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
       })
    )
    

# PETS
class PetsForm(forms.ModelForm):
    """
    Formulario para crear y editar mascotas
    
    Permite crear y editar una mascota por completo incluida su foto
    """
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[0-9]/g, '')",
        })
    )
    
    color = forms.CharField(
        label = "Color",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[0-9]/g, '')",
        })
    )
    
    birthdate = forms.DateField(
        initial=datetime.date.today,
        label="Fecha de nacimiento",
        widget=forms.DateInput(
            format="%Y-%m-%d",
            
            attrs={
                "type": "date",
                "max": datetime.date.today().isoformat()
            }
        ),
    )
    
    microchip = forms.CharField(
        label = "Microchip",
        max_length = 500,
        required = False,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    sterilized = forms.BooleanField(
        label = "Esterilizado",
        required = False,
    )
    
    species = forms.CharField(
        label = "Raza",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )

    archivo = forms.FileField(
        label = "Foto",
        required = False,
        widget = forms.FileInput(attrs={
            'accept': 'image/*',
        })
    )
    
    notes = forms.CharField(
        label = "Notas",
        max_length = 3000,
        required = False,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 4,
        })
    )
    
    ownerid = forms.Select(
    )
    
    class Meta:
        model = Pet
        fields = [
            "name",
            "color",
            "gender",
            "birthdate",
            "microchip",
            "sterilized",
            "species",
            "notes",
            "ownerid"
        ]
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["ownerid"].required = True
        self.fields["ownerid"].empty_label = "Seleccione un dueño..."
        

class PetAdminForm(forms.ModelForm):
    """
    Formulario para el panel adminsitrativo donde se maneja de forma personalizada la carga de la foto
    """
    archivo = forms.FileField(
        label="Foto",
        required=False,
        widget=UnfoldAdminFileFieldWidget(attrs={'accept': 'image/*'})
    )

    class Meta:
        model = Pet
        exclude = ('photo', 'mimetype')
        
class AppointmentForm(forms.ModelForm):
    """
    Formulario para creacion y edicion de citas
    """
    scheduled = forms.DateTimeField(
        label = "Fecha de cita",
        required = True,
        widget = forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M',
            attrs={
                'type': 'datetime-local',
                'placeholder': 'Ingrese',
                "min": datetime.date.today().isoformat()
            },    
        )
    )
    
    reason = forms.CharField(
        label="Motivo de cita",
        max_length = 1000,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    notes = forms.CharField(
        label = "Notas",
        max_length = 3000,
        required = False,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 4,
        })
    )
    
    petid = forms.Select()
    
    veterinarianid = forms.Select()
    
    class Meta:
        model = Appointment
        fields = [
            "scheduled",
            "reason",
            "notes",
            'petid',
            "veterinarianid"
        ]
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["petid"].required = True
        self.fields["petid"].empty_label = "Seleccione una mascota..."
                    
        # Fecha minima
        tomorrow = datetime.date.today() + datetime.timedelta(days=1)
        self.fields["scheduled"].widget.attrs["min"] = f"{tomorrow.isoformat()}T00:00"
        
        self.fields["veterinarianid"].required = True
        self.fields["veterinarianid"].empty_label = "Seleccione un veterinario..."
        self.fields["veterinarianid"].queryset = User.objects.filter(groups__name='Veterinario').distinct().order_by('username')
        
        
        
# Tipos de vacunas
class VaccTypesForm(forms.ModelForm):
    """
    Formulario para crear y editar tipos de vacunas
    """
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )

    dsc = forms.CharField(
        label = "Descripción",
        max_length = 1000,
        required = False,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 4,
        })
    )
    
    class Meta:
        model = Vaccinationstype
        fields = [
            "name",
            "dsc"
        ]
        
# Tipos de vacunas
class TreatTypesForm(forms.ModelForm):
    """
    Formulario para crear y editar tipos de tratamientos
    """
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )

    dsc = forms.CharField(
        label = "Descripción",
        max_length = 1000,
        required = False,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 4,
        })
    )
    
    class Meta:
        model = Treatmenttype
        fields = [
            "name",
            "dsc"
        ]
       
# Profile
class ProfileForm(forms.ModelForm):
    """
    Formulario para crear y editar usuarios veterinarios o clientes
    """
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[0-9]/g, '')",
        })
    )
    
    lastname = forms.CharField(
        label = "Apellido",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[0-9]/g, '')",
        })
    )
    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    username = forms.CharField(
        label = "Username",
        max_length = 128,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. nomape123',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    phone = forms.CharField(
        label = "Teléfono",
        max_length = 64,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[^0-9]/g, '')",
        })
    )
    
    address = forms.CharField(
        label = "Dirección",
        max_length = 500,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese una dirección',
        })
    )

    group = forms.ModelChoiceField(
        label = "Grupo",
        queryset = Group.objects.all().order_by('name'),
        required = True,
        empty_label = "Seleccione un grupo..."
    )

    password = forms.CharField(
        label = "Contraseña",
        required = False,
        widget = PasswordInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )
    
    class Meta:
        model = Profile
        fields = [
            "name",
            "lastname",
            "phone",
            "address"
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            # Si es edicion no es requerida, solo si quiere cambiarsela
            self.fields["password"].required = False
            self.fields["password"].help_text = "Dejar vacío si no desea cambiar la contraseña"
        else:
            # Si es creando, si se la pedimos requerido por que no podemos dejarla vacia
            self.fields["password"].required = True
        
        
# Vacunas
class VaccinationForm(forms.ModelForm):
    """
    Formulario para crear y editar vacunas
    """
    petid = forms.CharField(
        label = "Mascota",
        disabled = True,
    )

    appointmentid = forms.Select()
    
    
    serial = forms.CharField(
        label = "Serial",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    vactype = forms.Select()
    
    aplieddate = forms.DateField(
        label = "Fecha de aplicación",
        required = True,
        widget = forms.DateInput(
            format='%Y-%m-%d',
            attrs={
                'type': 'date',
            },    
        )
    )
    
    nextdate = forms.DateField(
        label = "Proxima aplicación",
        required = True,
        widget = forms.DateInput(
            format='%Y-%m-%d',
            attrs={
                'type': 'date',
                'min': datetime.date.today().isoformat()
            },    
        )
    )

    notes = forms.CharField(
        label = "Notas",
        max_length = 3000,
        required = False,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 4,
        })
    )
    
    class Meta:
        model = Vaccination
        fields = [
            "petid",
            "appointmentid",
            "serial",
            "vactype",
            "aplieddate",
            "nextdate",
            "notes",
        ]
        
    def __init__(self, *args, **kwargs):
        pet = kwargs.pop('pet', None)
        super().__init__(*args, **kwargs)
        self.fields["vactype"].required = True
        self.fields["vactype"].empty_label = "Seleccione un tipo de vacuna..."
        self.fields["appointmentid"].required = True
        self.fields["appointmentid"].empty_label = "Seleccione una cita..."
        if pet is not None:
            self.fields["petid"].initial = pet
            self.fields["appointmentid"].queryset = Appointment.objects.filter(petid=pet).order_by('-scheduled')
        
        
        
# Tratamientos
class TreatmentForm(forms.ModelForm):
    """
    Formulario para crear y editar tratamientos
    """
    petid = forms.CharField(
        label = "Mascota",
        disabled = True,
    )

    appointmentid = forms.Select()
    treatid = forms.Select()

    observations = forms.CharField(
        label = "Descripción",
        max_length = 3000,
        required = False,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 4,
        })
    )
    
    class Meta:
        model = Treatment
        fields = [
            "petid",
            "appointmentid",
            "treatid",
            "observations",
        ]
        
    def __init__(self, *args, **kwargs):
        pet = kwargs.pop('pet', None)
        super().__init__(*args, **kwargs)
        self.fields["treatid"].required = True
        self.fields["treatid"].empty_label = "Seleccione un tipo de tratamiento..."
        self.fields["appointmentid"].required = True
        self.fields["appointmentid"].empty_label = "Seleccione una cita..."
        if pet is not None:
            self.fields["petid"].initial = pet
            self.fields["appointmentid"].queryset = Appointment.objects.filter(petid=pet).order_by('-scheduled')

    def clean(self):
        cleaned_data = super().clean()
        appointment = cleaned_data.get('appointmentid')
        aplieddate = cleaned_data.get('aplieddate')
        if appointment and aplieddate and aplieddate != appointment.scheduled.date():
            self.add_error('aplieddate', "La fecha de aplicación debe coincidir con el día de la cita médica.")
        return cleaned_data


# Recetas
class RecipeForm(forms.ModelForm):
    """
    Formulario para crear y editar recetas
    """
    petid = forms.CharField(
        label = "Mascota",
        disabled = True,
    )

    appointmentid = forms.Select()
    
    medicines = forms.CharField(
        label = "Medicamentos",
        max_length = 254,
        required = True,
        help_text = "Separadas por coma (,)",
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. Amoxicilina, Ibuprofeno',
        })
    )
       
    indications = forms.CharField(
        label = "Indicaciones",
        max_length = 254,
        required = True,
        help_text = "Separadas por coma (,)",
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. Tomar con Agua, Reposo',
        })
    ) 

    frequency = forms.CharField(
        label = "Frecuencia",
        max_length = 1000,
        required = True,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 3,
        })
    )

    class Meta:
        model = Recipe
        fields = [
            "petid",
            "appointmentid",
            "medicines",
            "indications",
            "frequency",
        ]

    def __init__(self, *args, **kwargs):
        pet = kwargs.pop('pet', None)
        super().__init__(*args, **kwargs)
        self.fields["appointmentid"].required = True
        self.fields["appointmentid"].empty_label = "Seleccione una cita..."
        if pet is not None:
            self.fields["petid"].initial = pet
            self.fields["appointmentid"].queryset = Appointment.objects.filter(petid=pet).order_by('-scheduled')

    def clean(self):
        cleaned_data = super().clean()
        appointment = cleaned_data.get('appointmentid')
        aplieddate = cleaned_data.get('aplieddate')
        if appointment and aplieddate and aplieddate != appointment.scheduled.date():
            self.add_error('aplieddate', "La fecha de aplicación debe coincidir con el día de la cita médica.")
        return cleaned_data


# Atencion de consulta (cuando la mascota asiste a la cita)
class AppointmentAttendForm(forms.ModelForm):
    """
    Formulario corto para registrar la atencion medica de una cita
    """
    visitdate = forms.DateTimeField(
        label = "Fecha de asistencia",
        required = True,
        initial = datetime.datetime.now,
        widget = forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M',
            attrs={
                'type': 'datetime-local',
            },
        )
    )

    weight = forms.DecimalField(
        label = "Peso (kg)",
        max_digits = 5,
        decimal_places = 2,
        required = True,
        widget = forms.NumberInput(attrs={
            'step': '0.01',
            'placeholder': 'Ej. 4.50',
        })
    )

    symptoms = forms.CharField(
        label = "Síntomas",
        max_length = 500,
        required = True,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 3,
        })
    )

    diagnosis = forms.CharField(
        label = "Diagnóstico",
        max_length = 500,
        required = True,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 3,
        })
    )

    observations = forms.CharField(
        label = "Observaciones",
        max_length = 3000,
        required = False,
        widget = forms.Textarea(attrs={
            'placeholder': 'Ingrese',
            'rows': 4,
        })
    )

    class Meta:
        model = Appointment
        fields = [
            "visitdate",
            "weight",
            "symptoms",
            "diagnosis",
            "observations",
        ]


# Mi perfil (edicion propia del usuario autenticado)
class MyProfileForm(forms.ModelForm):
    """
    Formulario para que el usuario autenticado edite sus propios datos
    """
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[0-9]/g, '')",
        })
    )

    lastname = forms.CharField(
        label = "Apellido",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[0-9]/g, '')",
        })
    )

    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )

    username = forms.CharField(
        label = "Username",
        max_length = 128,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. nomape123',
            'oninput': "this.value = this.value.replace(/\s/g, '')",
        })
    )

    phone = forms.CharField(
        label = "Teléfono",
        max_length = 64,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
            'oninput': "this.value = this.value.replace(/[^0-9]/g, '')",
        })
    )

    address = forms.CharField(
        label = "Dirección",
        max_length = 500,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese una dirección',
        })
    )

    password = forms.CharField(
        label = "Nueva contraseña",
        required = False,
        help_text = "Dejar vacío si no desea cambiar la contraseña",
        widget = PasswordInput(attrs={
            'placeholder': 'Ingrese',
        })
    )

    profilepicture = forms.FileField(
        label = "Foto de perfil",
        required = False,
        widget = forms.FileInput(attrs={
            'accept': 'image/*',
        })
    )

    class Meta:
        model = Profile
        fields = [
            "name",
            "lastname",
            "email",
            "username",
            "phone",
            "address",
            "password",
            "profilepicture",
        ]


class ProfileAdminForm(forms.ModelForm):
    """
    Formulario para el panel administrativo para cargar la foto de perfil.
    """
    profilepicture = forms.FileField(
        label = "Foto de perfil",
        required = False,
        widget = UnfoldAdminFileFieldWidget(attrs={'accept': 'image/*'})
    )

    class Meta:
        model = Profile
        exclude = ('profilepicture', 'mimetype')