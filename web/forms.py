from django import forms
from django.contrib.auth.models import User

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
        widget = forms.PasswordInput()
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
        widget = forms.PasswordInput()
    )
    repwd = forms.CharField(
        label = "Confirmar Contraseña",
        max_length = 254,
        required = True,
        widget = forms.PasswordInput()
    )