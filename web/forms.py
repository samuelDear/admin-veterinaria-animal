from django import forms
from django.contrib.auth.models import User
from .models import Pet, Appointment, Vaccinationstype, Treatmenttype, Profile

import datetime

# Widgets
class PasswordInput(forms.PasswordInput):
    template_name = 'widgets/passwordInput.html'


class LoginUsuarioForm(forms.Form):
    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
        })
    )
    password = forms.CharField(
        label = "Contraseña",
        max_length = 254,
        required = True,
        widget = PasswordInput(attrs={
            'placeholder': '*******',
        })
    )
    
class RegisterUserForm(forms.Form):
    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
        })
    )
    username = forms.CharField(
        label = "Username",
        max_length = 128,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. nomape123',
        })
    )
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    lastname = forms.CharField(
        label = "Apellidos",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    phone = forms.CharField(
        label = "Teléfono",
        max_length = 64,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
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
        })
    )
    repwd = forms.CharField(
        label = "Confirmar Contraseña",
        max_length = 254,
        required = True,
       widget = PasswordInput(attrs={
            'placeholder': '*******',
       })
    )
class ForgotForm(forms.Form):
    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
        })
    )
    
class ChangeForm(forms.Form):
    pwd = forms.CharField(
        label = "Contraseña",
        max_length = 254,
        required = True,
        widget = PasswordInput(attrs={
            'placeholder': '*******',
        })
    )
    repwd = forms.CharField(
        label = "Confirmar Contraseña",
        max_length = 254,
        required = True,
       widget = PasswordInput(attrs={
            'placeholder': '*******',
       })
    )
    

# PETS
class PetsForm(forms.ModelForm):
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    color = forms.CharField(
        label = "Color",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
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
    )
    
    species = forms.CharField(
        label = "Raza",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    notes = forms.CharField(
        label = "Notas",
        max_length = 3000,
        required = False,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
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
        
        
class AppointmentForm(forms.ModelForm):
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
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    weight = forms.DecimalField(
        label = "Peso",
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': '0.0',
        })
    )
    
    symptoms = forms.CharField(
        label = "Sintomas",
        max_length = 500,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    diagnosis = forms.CharField(
        label = "Diagnosticos",
        max_length = 500,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    observations = forms.CharField(
        label = "Observaciones",
        max_length = 3000,
        required = False,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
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
            "weight",
            "symptoms",
            "diagnosis",
            "observations",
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
        
        
        
# Tipos de vacunas
class VaccTypesForm(forms.ModelForm):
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
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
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
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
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
    name = forms.CharField(
        label = "Nombre",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    
    lastname = forms.CharField(
        label = "Apellido",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
        })
    )
    email = forms.EmailField(
        label = "Correo electronico",
        max_length = 254,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ej. correo@gmail.com',
        })
    )
    phone = forms.CharField(
        label = "Teléfono",
        max_length = 64,
        required = True,
        widget = forms.TextInput(attrs={
            'placeholder': 'Ingrese',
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
    
    class Meta:
        model = Profile
        fields = [
            "name",
            "lastname",
            "email",
            "phone",
            "address"
        ]