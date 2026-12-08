from django.shortcuts import render
from .forms import LoginUsuarioForm, ForgotForm, ChangeForm
from django.contrib.auth.decorators import login_required

# Create your views here.

# RUTAS DE LOGIN, RECUPERAR REGISTRO
def LoginAuthView(request):
    form = LoginUsuarioForm()
    
    return render(request, 'auth/login.html', {'form': form})
    
# Olvide clave
def ForgotView(request):
    
    form = ForgotForm()
    
    return render(request, 'auth/forgot.html', {'form': form})
    
# Cambiar clave
def ChangePwdView(request):
    form = ChangeForm()
    
    return render(request, 'auth/change.html', {'form': form})
    
    
# AUTH ROUTES
# Home
@login_required
def HomeView(request):
    return render(request, 'home/home.html')