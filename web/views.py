from django.shortcuts import render
from .forms import LoginUsuarioForm

# Create your views here.

# RUTAS DE LOGIN, RECUPERAR REGISTRO
def LoginAuthView(request):
    form = LoginUsuarioForm()
    
    return render(request, 'auth/login.html', {'form': form})
    
# Olvide clave
def ForgotView(request):
    
    return render(request, 'auth/forgot.html')
    
# Cambiar clave
def ChangePwdView(request):
    
    return render(request, 'auth/change.html')
    