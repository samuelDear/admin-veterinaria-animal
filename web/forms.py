from django import forms
from django.contrib.auth.models import User
from .models import GENDER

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
class PetsForm(forms.Form):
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
    
    gender = forms.ChoiceField(
        choices = GENDER,
        label = "Género",
        required = True,
    )
    
    birthdate = forms.DateField(
        initial = datetime.date.today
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
    