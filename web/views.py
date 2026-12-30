from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q, Count
import base64
from .forms import LoginUsuarioForm, ForgotForm, ChangeForm, PetsForm, AppointmentForm, VaccTypesForm, TreatTypesForm, RegisterUserForm, ProfileForm, VaccinationForm, TreatmentForm, RecipeForm, AppointmentAttendForm, MyProfileForm
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.contrib.auth.models import User, Group

from .models import Pet, Appointment, Recipe, Vaccination, Treatment, Vaccinationstype, Treatmenttype, Profile, Notification

import logging

logger = logging.getLogger("main")


class RegistroDuplicadoError(Exception):
    """Excepción lanzada cuando se intenta registrar un valor duplicado."""
    pass

# Create your views here.

# LANDING
def landingView(request):
    """
    Vista que renderiza el landing page
    
    Args:
        request: Peticion
        
    Returns:
        Vista landing.html
    """
    
    return render(request, 'landing.html')
    

# RUTAS DE LOGIN, RECUPERAR REGISTRO
def LoginAuthView(request):
    """
    Vista que renderiza el login y su logica para iniciar sesion y manejo de errores
    
    Args:
        request: Peticion
    
    Returns:
        Render de auth/login.html
    """
    if request.user.is_authenticated:
        return redirect('home')

    error = ''
    
    if request.method == "POST":
        form = LoginUsuarioForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            email = form.cleaned_data['email']
            pwd = form.cleaned_data['password']
            
            # Validamos que exista el usuario
            userExists = User.objects.filter(email=email.lower()).first()
            
            print(userExists)
            
            # Si es none, no existe,
            if userExists != None:
                # Si lllegamos aqui, hacemos login con las utilidades de django a ver si pasa la clave
                userAuth = authenticate(
                    request,
                    username = userExists.username,
                    password = pwd
                )
                
                # Si es None, no es valido
                if userAuth != None:
                    # Si error tiene algo, es que fallo...
                    if error:
                        return render(request, 'auth/login.html', {'form': form, 'error': error})
                        
                    login(request, userAuth)
                    Notification.objects.create(
                        userid=userAuth,
                        type='',
                        dsc=f"Nuevo inicio de sesión en tu cuenta ({timezone.localtime().strftime('%d/%m/%Y %H:%M')}).",
                    )
                    logger.info(f"El usuario '{email.lower()}' realizo un inicio de sesión")
                    return redirect('home')
                else:
                    logger.warning(f"Intento fallido de inicio de sesión para '{email.lower()}'")
                    error = 'Credenciales incorrectas'
            else:
                error = 'Credenciales incorrectas'
                
            logger.error(error)
            # Mostramos el error
            return render(request, 'auth/login.html', {'form': form, 'error': error})
    else:   
        form = LoginUsuarioForm()
    
        return render(request, 'auth/login.html', {'form': form})

# Olvide clave
def ForgotView(request):
    """
    Vista que renderiza el formulario de recuperar contrasena

    Args:
        request: Peticion

    Returns:
        Render de auth/forgot.html
    """
    
    form = ForgotForm()
    
    return render(request, 'auth/forgot.html', {'form': form})
    
# Cambiar clave
def ChangePwdView(request):
    """
    Vista que renderiza el formulario para cambiar claves

    Args:
        request: Peticion

    Returns:
        Render de auth/change.html
    """
    
    if request.method == "POST":
        form = ChangeForm(request.POST)
        
    else:
        form = ChangeForm()
        
        return render(request, 'auth/change.html', {'form': form})
    
def RegisterView(request):
    """
    Vista para creacion y registro de usuarios que tendran animales
    con su logica de creacion de usuario

    Args:
        request: Peticion

    Returns:
        Render de auth/register.html o redireccionamiento a home
    """
    error = ''
    
    if request.user.is_authenticated:
            return redirect('home')
    
    if request.method == "POST":
        form = RegisterUserForm(request.POST)
        
        print("isvalid", form.is_valid())
        print(form.cleaned_data)
        print('errors', form.errors)
        
        
        
        if form.is_valid():
            pwd = form.cleaned_data['pwd']
            email = form.cleaned_data['email']
            name  = form.cleaned_data['name']
            lastname = form.cleaned_data['lastname']
            phone = form.cleaned_data['phone']
            address = form.cleaned_data['address']
            username = form.cleaned_data['username']
            # Validamos si las claves coinciden
            if pwd != form.cleaned_data['repwd']:
                error = 'Las contraseñas no coinciden'
                
                
            #return render(request, 'auth/register.html', {'form': form, 'error': error}) 
                
            # Si coinciden vamos a register el usuario
            user = User.objects.create_user(username, email, pwd)
            
            # Obtenemos el grupo, si entro por aca es cliente
            group, _ = Group.objects.get_or_create(name = "Usuario")
            
            print(user)
            
            user.groups.add(group)
            
            # Creamos ahora su profile
            profile = Profile(
                name = name,
                lastname = lastname,
                contactemail = email,
                phone = phone,
                address = address,
                userid = user
            )
            
            profile.save()
            
            
            
            # Si lllegamos aqui, hacemos login con las utilidades de django a ver si pasa la clave
            userAuth = authenticate(
                request,
                username = username,
                password = pwd
            )
                            
            # Si es None, no es valido por LO QUE SEA
            if userAuth != None:
                # Si error tiene algo, es que fallo...
                if error:
                    logger.error(error)
                    return render(request, 'auth/register.html', {'form': form, 'error': error})
                    
                login(request, userAuth)
                
                logger.info(f"El usuario '{email.lower()}' se registro con exito")
                return redirect('home')
        else:
            error = form.errors
            
        
        # Si llega aqui mostramos el error
        return render(request, 'auth/register.html', {'form': form, 'error': error})
    else:
        form = RegisterUserForm()
        
        return render(request, 'auth/register.html', {'form': form})
    
    
# AUTHENTICATED ROUTES
# Home
@login_required
def HomeView(request):
    """
    Vista para el home autenticado con totales segun el rol
    
    Args:
        request: Peticion.
            
    Returns:
        Render de home/home.html.
    """
    user = request.user
    userGroup = user.groups.values_list('name', flat=True)
    now = timezone.now()

    # Si no es staff, todos los contadores van a sus mascotas etc como Usuario
    if not user.is_staff and 'Usuario' in userGroup:
        totalPets = Pet.objects.filter(ownerid=user).count()
        totalAppointments = Appointment.objects.filter(petid__ownerid=user).count()
        pendingAppointments = Appointment.objects.filter(
            petid__ownerid=user,
            visitdate__isnull=True,
            scheduled__gte=now
        ).count()
        totalVaccs = Vaccination.objects.filter(appointmentid__petid__ownerid=user).count()
        totalTreats = Treatment.objects.filter(appointmentid__petid__ownerid=user).count()
        totalRecipes = Recipe.objects.filter(appointmentid__petid__ownerid=user).count()
    else:
        totalPets = Pet.objects.count()
        totalAppointments = Appointment.objects.count()
        pendingAppointments = Appointment.objects.filter(
            visitdate__isnull=True,
            scheduled__gte=now
        ).count()
        totalVaccs = Vaccination.objects.count()
        totalTreats = Treatment.objects.count()
        totalRecipes = Recipe.objects.count()   

    # Ultimas 10 notificaciones
    notifications = Notification.objects.filter(userid=user).order_by('-createdat')[:10]

    return render(request, 'home/home.html', {
        'totalPets': totalPets,
        'totalAppointments': totalAppointments,
        'pendingAppointments': pendingAppointments,
        'totalVaccs': totalVaccs,
        'totalTreats': totalTreats,
        'totalRecipes': totalRecipes,
        'notifications': notifications,
    })


@login_required
def MyProfileView(request):
    """
    Vista para que el usuario autenticado edite su propio perfil
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/users/myProfileForm.html o redireccionamiento a home.
    """
    error = ''
    user = request.user
    profileRes = Profile.objects.filter(userid=user).first()

    if request.method == "POST":
        form = MyProfileForm(request.POST, request.FILES, instance=profileRes)
        try:
            if form.is_valid():
                email = form.cleaned_data['email']
                username = form.cleaned_data['username']
                password = form.cleaned_data['password']

                userFinded = User.objects.filter(username=username).exclude(id=user.id)
                if len(userFinded) > 0:
                    error = f"El username '{username}' ya se encuentra registrado"
                    raise RegistroDuplicadoError(error)

                emailFinded = User.objects.filter(email=email).exclude(id=user.id)
                if len(emailFinded) > 0:
                    error = f"El correo '{email}' ya se encuentra registrado"
                    raise RegistroDuplicadoError(error)

                profile = form.save(commit=False)
                profile.userid = user
                profile.contactemail = email
                if 'archivo' in request.FILES:
                    archivo_subido = request.FILES['archivo']
                    bytes_archivo = archivo_subido.read()
                    profile.profilepicture = base64.b64encode(bytes_archivo).decode('utf-8')
                    profile.mimetype = archivo_subido.content_type
                profile.save()

                user.username = username
                user.email = email
                user.first_name = form.cleaned_data['name']
                user.last_name = form.cleaned_data['lastname']
                if password:
                    user.set_password(password)
                user.save()

                if password:
                    update_session_auth_hash(request, user)

                logger.info(f"El usuario '{email}' actualizo su perfil")
                return redirect('home')
        except RegistroDuplicadoError as e:
            logger.warning(str(e))
        except Exception as e:
            error = "Error al actualizar el perfil"
            logger.error(f"Error al actualizar mi perfil '{user.id}': {e}")

        return render(request, 'home/users/myProfileForm.html', {'form': form, 'error': error})
    else:
        initial = {
            'email': profileRes.contactemail if profileRes else user.email,
            'username': user.username,
            'name': profileRes.name if profileRes else user.first_name,
            'lastname': profileRes.lastname if profileRes else user.last_name,
        }
        form = MyProfileForm(instance=profileRes, initial=initial)

        return render(request, 'home/users/myProfileForm.html', {'form': form})


@login_required
def ProfilePhotoView(request, profileid):
    """Muestra la foto de perfil de un usuario decodificada desde base64.

    Args:
        request: Peticion.
        profileid: Identificador del perfil a renderizar la foto.

    Returns:
        HttpResponse con la imagen o 404 si no tiene foto.
    """
    profile = get_object_or_404(Profile, id=profileid)
    if profile.profilepicture:
        contenido_bytes = base64.b64decode(profile.profilepicture)
        return HttpResponse(contenido_bytes, content_type=profile.mimetype or 'image/jpeg')
    else:
        return HttpResponse("No hay imagen disponible para este perfil.", status=404)
    
@login_required
@permission_required('web.view_pet', raise_exception=True)
def PetsListView(request):
    """
    Vista para el listado de mascotas
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/pets/petsList.html.
    """
    
    user = request.user
    
    userGroup = request.user.groups.values_list('name', flat=True)
    
    #print('staff', user.is_staff)
    
    #print('groups', request.user.groups.values_list('name', flat=True))
    
    #print('user', dir(user))
    
    limit = int(request.GET.get('limit', 10))
    page_number = int(request.GET.get('page', 1))
    filter_text = request.GET.get('filter', '').strip()

    pets = Pet.objects.select_related('ownerid').all().order_by('name')
    
    # Si es un usuario, le mandamos solo sus mascotas
    if not user.is_staff and 'Usuario' in userGroup:
        pets = pets.filter(ownerid = user)
    
    if filter_text:
        pets = pets.filter(
            Q(name__icontains=filter_text) |
            Q(species__icontains=filter_text) |
            Q(ownerid__username__icontains=filter_text)
        )

    paginator = Paginator(pets, limit)
    pageObj = paginator.get_page(page_number)

    return render(request, 'home/pets/petsList.html', {
        'list': pageObj,
        'limit': limit,
        'filter': filter_text,
    })

@login_required
@permission_required('web.add_pet', raise_exception=True)
def PetsFormView(request):
    """
    Formulario para creacion de mascotas
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/pets/petsForm.html o redireccionamiento de petslist
    """
    error = ''
        
    if request.method == "POST":
        form = PetsForm(request.POST, request.FILES)
        try:
            if form.is_valid():
                instancia = form.save(commit=False)

                if 'archivo' in request.FILES:
                    archivo_subido = request.FILES['archivo']
                    bytes_archivo = archivo_subido.read()
                    base64_str = base64.b64encode(bytes_archivo).decode('utf-8')
                    instancia.photo = base64_str
                    instancia.mimetype = archivo_subido.content_type

                instancia.save()
                logger.info(f"La mascota '{form.cleaned_data['name']}' fue creado con exito")
                return redirect('petslist')
        except Exception as e:
            error = "Error al guardar la mascota"
            logger.error(f"Error al crear mascota: {e}")

        # Mostramos el error
        return render(request, 'home/pets/petsForm.html', {'form': form, 'error': error})
    else:   
        form = PetsForm()
    
        return render(request, 'home/pets/petsForm.html', {'form': form})
    
    
@login_required
@permission_required('web.change_pet', raise_exception=True)
def PetsFormEditView(request, petid):
    """
    Formulario para edicion de mascotas
    
    Args:
        request: Peticion.
        petid: Identificador de la mascota a editar
        
    Returns:
        Render de home/pets/petsForm.html o redireccionamiento de petslist
    """
    error = ''
    
    petRes = get_object_or_404(Pet, id=petid)
    if request.method == "POST":
        form = PetsForm(request.POST, request.FILES, instance = petRes)
        try:
            if form.is_valid():
                instancia = form.save(commit=False)

                if 'archivo' in request.FILES:
                    archivo_subido = request.FILES['archivo']
                    bytes_archivo = archivo_subido.read()
                    base64_str = base64.b64encode(bytes_archivo).decode('utf-8')
                    instancia.photo = base64_str
                    instancia.mimetype = archivo_subido.content_type

                instancia.save()
                logger.info(f"La mascota '{form.cleaned_data['name']}' fue actualizada con exito")
                return redirect('petslist')
        except Exception as e:
            error = "Error al actualizar la mascota"
            logger.error(f"Error al editar mascota '{petid}': {e}")

        # Mostramos el error
        return render(request, 'home/pets/petsForm.html', {'form': form, 'error': error})
    else:   
        form = PetsForm(instance = petRes)
    
        return render(request, 'home/pets/petsForm.html', {'form': form})


@login_required
def PetsPhotoView(request, petid):
    """
    Vista para mostrar la foto de una mascota decodificada desde base64
    
    Args:
        request: Peticion.
        petid: Identificador de la mascota a renderizar la foto
        
    Returns:
        Buffer de la imagen si posee o 404 en el caso de que no
    """
    user = request.user
    userGroup = user.groups.values_list('name', flat=True)
    pet = get_object_or_404(Pet, id=petid)

    # Validacion por si entra por la url directo
    if not user.is_staff and 'Usuario' in userGroup and pet.ownerid != user:
        raise PermissionDenied

    if pet.photo:
        b64_data = pet.photo

        contenido_bytes = base64.b64decode(b64_data)
        return HttpResponse(contenido_bytes, content_type=pet.mimetype)
    else:
        return HttpResponse("No hay imagen disponible para esta mascota.", status=404)


@login_required
@permission_required('web.view_pet', raise_exception=True)
def PetsDetailView(request, petid):
    """
    Vista para ver el detalle completo de una mascota
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/pets/petDetail.html.
    """
    user = request.user
    userGroup = user.groups.values_list('name', flat=True)
    pet = get_object_or_404(Pet.objects.select_related('ownerid'), id=petid)

    # Validacion por si entra por la url directo
    if not user.is_staff and 'Usuario' in userGroup and pet.ownerid != user:
        raise PermissionDenied

    owner = Profile.objects.filter(userid=pet.ownerid).first()

    # Paginacion de citas
    app_limit = int(request.GET.get('app_limit', 5))
    app_page = int(request.GET.get('app_page', 1))
    appointments = Appointment.objects.select_related('veterinarianid').filter(petid=pet).order_by('-scheduled')
    app_page_obj = Paginator(appointments, app_limit).get_page(app_page)

    # Paginacion de vacunas
    vac_limit = int(request.GET.get('vac_limit', 5))
    vac_page = int(request.GET.get('vac_page', 1))
    vaccinations = Vaccination.objects.select_related('vactype', 'appointmentid').filter(appointmentid__petid=pet).order_by('-aplieddate')
    vac_page_obj = Paginator(vaccinations, vac_limit).get_page(vac_page)

    # Paginacion de tratamientos
    treat_limit = int(request.GET.get('treat_limit', 5))
    treat_page = int(request.GET.get('treat_page', 1))
    treatments = Treatment.objects.select_related('treatid', 'appointmentid').filter(appointmentid__petid=pet).order_by('-createdat')
    treat_page_obj = Paginator(treatments, treat_limit).get_page(treat_page)

    # Paginacion de recetas
    rec_limit = int(request.GET.get('rec_limit', 5))
    rec_page = int(request.GET.get('rec_page', 1))
    recipes = Recipe.objects.select_related('appointmentid').filter(appointmentid__petid=pet).order_by('-createdat')
    rec_page_obj = Paginator(recipes, rec_limit).get_page(rec_page)

    return render(request, 'home/pets/petDetail.html', {
        'pet': pet,
        'owner': owner,
        'now': timezone.now(),
        'app_list': app_page_obj,
        'app_limit': app_limit,
        'vac_list': vac_page_obj,
        'vac_limit': vac_limit,
        'treat_list': treat_page_obj,
        'treat_limit': treat_limit,
        'rec_list': rec_page_obj,
        'rec_limit': rec_limit,
    })
    
@login_required
@permission_required('web.add_appointment', raise_exception=True)
def AppointmentCreateView(request):
    """
    Vista para creacion de citas
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/appointments/appointmentsForm.html.
    """
    error = ''
    
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        try:
            if form.is_valid():
                cita = form.save()
                Notification.objects.create(
                    userid=cita.petid.ownerid,
                    type='CREATED',
                    dsc=f"Se agendó una cita para {cita.petid.name} ({cita.reason}).",
                    metadata={'ref_id': str(cita.id)},
                )
                logger.info("Se creo una cita con exito")
                return redirect('appointmentsList')
        except Exception as e:
            error = "Error al crear la cita"
            logger.error(f"Error al crear cita: {e}")

        # Mostramos el error
        return render(request, 'home/appointments/appointmentsForm.html', {'form': form, 'error': error})
    else:   
        petid = request.GET.get('petid')
        if petid:
            form = AppointmentForm(initial={'petid': petid})
        else:
            form = AppointmentForm()
    
        return render(request, 'home/appointments/appointmentsForm.html', {'form': form})
    
@login_required
@permission_required('web.view_appointment', raise_exception=True)
def AppointmentListView(request):
    """
    Vistas para el listado de citas
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/appointments/appointmentsList.html.
    """
    
    user = request.user
        
    userGroup = request.user.groups.values_list('name', flat=True)
    
    limit = int(request.GET.get('limit', 10))
    page_number = int(request.GET.get('page', 1))
    filter_text = request.GET.get('filter', '').strip()

    appointments = Appointment.objects.select_related('petid').all().order_by('-scheduled')
    
    
    # Si es un usuario, le mandamos solo las citas de sus mascotas
    if not user.is_staff and 'Usuario' in userGroup:
        appointments = appointments.filter(petid__ownerid = user)
    elif not user.is_staff and 'Veterinario' in userGroup:
        appointments = appointments.filter(veterinarianid = user)
    
    if filter_text:
        appointments = appointments.filter(
            Q(petid__name__icontains=filter_text)
        )

    paginator = Paginator(appointments, limit)
    pageObj = paginator.get_page(page_number)

    return render(request, 'home/appointments/appointmentsList.html', {
        'list': pageObj,
        'limit': limit,
        'filter': filter_text,
        'now': timezone.now(),
    })

@login_required
@permission_required('web.change_appointment', raise_exception=True)
def AppointmentEditView(request, appid):
    """
    Vistas para la edicion de citas
    
    Args:
        request: Peticion.
        appid: Identificador de la cita a editar
        
    Returns:
        Render de home/appointments/appointmentsForm.html o redireccionamiento a appointmentsList.
    """
    error = ''
    
    appRes = get_object_or_404(Appointment, id=appid)

    # Validacion por si entra por la url directo (solo staff o el veterinario asignado)
    if not request.user.is_staff and appRes.veterinarianid != request.user:
        raise PermissionDenied

    if request.method == "POST":
        form = AppointmentForm(request.POST, instance = appRes)
        try:
            if form.is_valid():
                form.save()
                logger.info(f"Se edito la cita '{appid}' con exito")
                return redirect('appointmentsList')
        except Exception as e:
            error = "Error al actualizar la cita"
            logger.error(f"Error al editar cita '{appid}': {e}")

        # Mostramos el error
        return render(request, 'home/appointments/appointmentsForm.html', {'form': form, 'error': error})
    else:   
        form = AppointmentForm(instance = appRes)
    
        return render(request, 'home/appointments/appointmentsForm.html', {'form': form})


@login_required
@permission_required('web.change_appointment', raise_exception=True)
def AppointmentAttendView(request, appid):
    """
    Vista corta para registrar que la mascota asistio a la consulta
    
    Args:
        request: Peticion.
        appid: Identificador de la cita a renderizar
        
    Returns:
        Render de home/appointments/appointmentAttendForm.html o redireccionamiento a detailPet.
    """
    error = ''
    appRes = get_object_or_404(Appointment.objects.select_related('petid', 'veterinarianid'), id=appid)

    # Validacion por si entra por la url directo (solo staff o el veterinario asignado)
    if not request.user.is_staff and appRes.veterinarianid != request.user:
        raise PermissionDenied

    if request.method == "POST":
        form = AppointmentAttendForm(request.POST, instance=appRes)
        try:
            if form.is_valid():
                form.save()
                logger.info(f"Se registro la consulta de la mascota '{appRes.petid.name}'")
                return redirect('detailPet', petid=appRes.petid.id)
        except Exception as e:
            error = "Error al registrar la atencion de la cita"
            logger.error(f"Error al atender cita '{appid}': {e}")

        return render(request, 'home/appointments/appointmentAttendForm.html', {
            'form': form,
            'appointment': appRes,
            'error': error,
        })
    else:
        form = AppointmentAttendForm(instance=appRes)

        return render(request, 'home/appointments/appointmentAttendForm.html', {
            'form': form,
            'appointment': appRes,
        })


@login_required
@permission_required('web.delete_appointment', raise_exception=True)
def AppointmentDeleteView(request, appid):
    """
    Vista para eliminar una cita por su ID (solo si no ha sido atendida)
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/recipes/recipeList.html.
    """
    appRes = get_object_or_404(Appointment, id=appid)

    # Validacion por si entra por la url directo (solo staff o el veterinario asignado)
    if not request.user.is_staff and appRes.veterinarianid != request.user:
        raise PermissionDenied

    if request.method == "POST" and appRes.visitdate is None:
        try:
            owner = appRes.petid.ownerid
            pet_name = appRes.petid.name
            motivo = appRes.reason
            appRes.delete()
            Notification.objects.create(
                userid=owner,
                type='CANCELED',
                dsc=f"Se canceló la cita de {pet_name} ({motivo}).",
            )
            logger.info(f"La cita '{motivo}' fue eliminada con exito")
        except Exception as e:
            logger.error(f"Error al eliminar cita '{appid}': {e}")

    return redirect('appointmentsList')
    
    
@login_required
@permission_required('web.view_recipe', raise_exception=True)
def RecipeDetailView(request, recipeid):
    """
    Vista para ver el detalle de una receta
    
    Args:
        request: Peticion.
        recipeid: Identificador del recipe a renderizar
        
    Returns:
        Render de home/recipes/recipeDetail.html.
    """
    user = request.user
    userGroup = user.groups.values_list('name', flat=True)
    recipe = get_object_or_404(
        Recipe.objects.select_related('appointmentid', 'appointmentid__petid', 'appointmentid__veterinarianid'),
        id=recipeid
    )

    # Validacion por si entra por la url directo
    if not user.is_staff and 'Usuario' in userGroup and recipe.appointmentid.petid.ownerid != user:
        raise PermissionDenied

    return render(request, 'home/recipes/recipeDetail.html', {
        'recipe': recipe,
    })


@login_required
@permission_required('web.view_recipe', raise_exception=True)
def RecipesListView(request):
    """
    Vista para el listado de recipes
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/recipes/recipeList.html.
    """
    
    user = request.user
            
    userGroup = request.user.groups.values_list('name', flat=True)
        
    limit = int(request.GET.get('limit', 10))
    page_number = int(request.GET.get('page', 1))
    filter_text = request.GET.get('filter', '').strip()

    recipes = Recipe.objects.select_related('appointmentid').all().order_by('-createdat')
    
    
    # Si es un usuario, le mandamos solo las recetas de sus mascotas
    if not user.is_staff and 'Usuario' in userGroup:
        recipes = recipes.filter(appointmentid__petid__ownerid = user)
            
            
    if filter_text:
        recipes = recipes.filter(
            Q(appointmentid__petid__name__icontains=filter_text)
        )

    paginator = Paginator(recipes, limit)
    pageObj = paginator.get_page(page_number)

    return render(request, 'home/recipes/recipeList.html', {
        'list': pageObj,
        'limit': limit,
        'filter': filter_text,
    })


@login_required
@permission_required('web.add_recipe', raise_exception=True)
def RecipeCreateView(request, petid):
    """
    Vista para agregar una receta a una mascota
    
    Args:
        request: Peticion.
        petid: Identificador de la mascota a la cual se le asigna la receta por URL.
        
    Returns:
        Render de home/recipes/recipeForm.html o redireccionamiento a detailPet.
    """
    error = ''
    pet = get_object_or_404(Pet, id=petid)
    appointments = Appointment.objects.filter(petid=pet).order_by('-scheduled')

    if request.method == "POST":
        form = RecipeForm(request.POST, pet=pet, instance=Recipe(medicines=[], indications=[]))
        try:
            if form.is_valid():
                rec = form.save(commit=False)
                rec.medicines = [m.strip() for m in form.cleaned_data['medicines'].split(',') if m.strip()]
                rec.indications = [i.strip() for i in form.cleaned_data['indications'].split(',') if i.strip()]
                rec.save()
                Notification.objects.create(
                    userid=pet.ownerid,
                    type='CREATED',
                    dsc=f"Se registró una nueva receta médica para {pet.name}.",
                    metadata={'ref_id': str(rec.id)},
                )
                logger.info(f"La receta fue registrada para el animal '{pet.name}'")
                return redirect('detailPet', petid=pet.id)
        except Exception as e:
            error = "Error al registrar la receta"
            logger.error(f"Error al crear receta para '{petid}': {e}")

        return render(request, 'home/recipes/recipeForm.html', {
            'form': form,
            'pet': pet,
            'appointQty': len(appointments),
            'error': error,
        })
    else:
        form = RecipeForm(pet=pet)

        return render(request, 'home/recipes/recipeForm.html', {
            'form': form,
            'pet': pet,
            'appointQty': len(appointments),
        })
        

@login_required
@permission_required('web.view_vaccination', raise_exception=True)
def VaccinationsListView(request):
    """
    Vista para listas las vacunaciones
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/vaccinations/vaccList.html.
    """
    
    user = request.user
                
    userGroup = request.user.groups.values_list('name', flat=True)
    
    limit = int(request.GET.get('limit', 10))
    page_number = int(request.GET.get('page', 1))
    filter_text = request.GET.get('filter', '').strip()

    vacc = Vaccination.objects.select_related('vactype').all().order_by('-aplieddate')
    
    
     # Si es un usuario, le mandamos solo vacunas de sus mascotas
    if not user.is_staff and 'Usuario' in userGroup:
        vacc = vacc.filter(appointmentid__petid__ownerid = user)
            
    if filter_text:
        vacc = vacc.filter(
            Q(serial__icontains=filter_text) |
            Q(vactype__name__icontains=filter_text)
        )

    paginator = Paginator(vacc, limit)
    pageObj = paginator.get_page(page_number)

    return render(request, 'home/vaccinations/vaccList.html', {
        'list': pageObj,
        'limit': limit,
        'filter': filter_text,
    })



@login_required
@permission_required('web.add_vaccination', raise_exception=True)
def VaccCreateView(request, petid):
    """
    Vista para agregar una vacuna a una mascota
    
    Args:
        request: Peticion.
        petid: Identificador de la mascota relacionada con la vacuna para logger y redirect.
        
    Returns:
        Render de home/vaccinations/vaccForm.html o redireccionamiento hacia detailPet.
    """
    error = ''
    # Obtenemos los datos para precargarlos en el formulario
    pet = get_object_or_404(Pet, id=petid)
    appointments = Appointment.objects.filter(petid=pet).order_by('-scheduled')

    if request.method == "POST":
        form = VaccinationForm(request.POST, pet=pet)
        try:
            if form.is_valid():
                appointment = form.cleaned_data['appointmentid']
                aplieddate = form.cleaned_data['aplieddate']
                if aplieddate != appointment.scheduled.date():
                    error = "La fecha de aplicación debe coincidir con el día de la cita médica."
                else:
                    vacc = form.save()
                    Notification.objects.create(
                        userid=pet.ownerid,
                        type='CREATED',
                        dsc=f"Se registró la vacuna '{vacc.vactype}' para {pet.name}.",
                        metadata={'ref_id': str(vacc.id)},
                    )
                    logger.info(f"La vacuna '{form.cleaned_data['serial']}' fue registrada para el animal '{pet.name}'")
                    return redirect('detailPet', petid=pet.id)
        except Exception as e:
            error = "Error al registrar la vacuna"
            logger.error(f"Error al crear vacuna para '{petid}': {e}")

        return render(request, 'home/vaccinations/vaccForm.html', {
            'form': form,
            'pet': pet,
            'appointQty': len(appointments),
            'error': error,
        })
    else:
        form = VaccinationForm(pet=pet)

        return render(request, 'home/vaccinations/vaccForm.html', {
            'form': form,
            'pet': pet,
            'appointQty': len(appointments),
        })

@login_required
@permission_required('web.view_treatment', raise_exception=True)
def TreatmentListView(request):
    """
    Vista para el listado de tratamientos
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/treatments/treatmentList.html.
    """
    
    user = request.user
                    
    userGroup = request.user.groups.values_list('name', flat=True)
    limit = int(request.GET.get('limit', 10))
    page_number = int(request.GET.get('page', 1))
    filter_text = request.GET.get('filter', '').strip()

    treat = Treatment.objects.select_related('treatid').all().order_by('-createdat')
    
    
    # Si es un usuario, le mandamos solo los tratamientos de sus mascotas
    if not user.is_staff and 'Usuario' in userGroup:
        treat = treat.filter(appointmentid__petid__ownerid = user)
        
    if filter_text:
        treat = treat.filter(
            Q(treatid__name__icontains=filter_text) |
            Q(observations__icontains=filter_text)
        )

    paginator = Paginator(treat, limit)
    pageObj = paginator.get_page(page_number)

    return render(request, 'home/treatments/treatmentList.html', {
        'list': pageObj,
        'limit': limit,
        'filter': filter_text,
    })


@login_required
@permission_required('web.add_treatment', raise_exception=True)
def TreatCreateView(request, petid):
    """
    Vista para agregar un tratamiento a una mascota
    
    Args:
        request: Peticion.
        petid: Identificador de la mascota
        
    Returns:
        Render de home/treatments/treatmentForm.html.
    """
    error = ''
    pet = get_object_or_404(Pet, id=petid)
    appointments = Appointment.objects.filter(petid=pet).order_by('-scheduled')

    if request.method == "POST":
        form = TreatmentForm(request.POST, pet=pet)
        try:
            if form.is_valid():
                treat = form.save()
                Notification.objects.create(
                    userid=pet.ownerid,
                    type='CREATED',
                    dsc=f"Se registró el tratamiento '{treat.treatid}' para {pet.name}.",
                    metadata={'ref_id': str(treat.id)},
                )
                logger.info(f"El tratamiento '{form.cleaned_data['treatid']}' fue registrado para '{pet.name}'")
                return redirect('detailPet', petid=pet.id)
        except Exception as e:
            error = "Error al registrar el tratamiento"
            logger.error(f"Error al crear tratamiento para '{petid}': {e}")

        return render(request, 'home/treatments/treatmentForm.html', {
            'form': form,
            'pet': pet,
            'appointQty': len(appointments),
            'error': error,
        })
    else:
        form = TreatmentForm(pet=pet)

        return render(request, 'home/treatments/treatmentForm.html', {
            'form': form,
            'pet': pet,
            'appointQty': len(appointments),
        })

@login_required
@permission_required('web.view_vaccinationstype', raise_exception=True)
def VaccTypesListView(request):
    """
    Vistas para tipos de vacunacion
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/vaccTypes/vaccTypesList.html.
    """
    limit = int(request.GET.get('limit', 10))
    page_number = int(request.GET.get('page', 1))
    filter_text = str(request.GET.get('filter', '')).strip()

    vaccTypes = Vaccinationstype.objects.all().order_by('name')
    if filter_text:
        vaccTypes = vaccTypes.filter(Q(name__icontains=filter_text) | Q(dsc__icontains=filter_text))

    paginator = Paginator(vaccTypes, limit)
    pageObj = paginator.get_page(page_number)

    return render(request, 'home/vaccTypes/vaccTypesList.html', {
        'list': pageObj,
        'limit': limit,
        'filter': filter_text,
    })

@login_required
@permission_required('web.add_vaccinationstype', raise_exception=True)
def VaccTypesCreateView(request):
    """
    Vistas para crear diferentes tipos de vacunas
    
    Args:
        request: Peticion.
        vacctypeid: Identificador del tipo de vacunacion.
        
    Returns:
        Render de home/vaccTypes/vaccTypesForm.html o redireccionamiento a vaccTypesList.
    """
    error = ''
        
    if request.method == "POST":
        try:
            form = VaccTypesForm(request.POST)
            print(form.is_valid())
            print(form.cleaned_data)
            if form.is_valid():
                
                # Validamos si ya existe un tipo de vacuna con el mismo nombre
                vaccFinded = Vaccinationstype.objects.filter(name = form.cleaned_data["name"])
                
                print(len(vaccFinded))
                # Si es mayor a 0, retornamos error
                if len(vaccFinded) > 0:
                    error = f"El tipo de vacuna '{form.cleaned_data['name']}' ya se encuentra registrada"
                    raise RegistroDuplicadoError(error)
                
                form.save()
                logger.info(f"El tipo de vacuna '{form.cleaned_data['name']}' fue creada con exito")
                return redirect('vaccTypesList')
        except RegistroDuplicadoError as e:
            logger.warning(str(e))
        except Exception as e:
            error = "Error al crear el tipo de vacuna"
            logger.error(f"Error al crear tipo de vacuna: {e}")

        # Mostramos el error
        return render(request, 'home/vaccTypes/vaccTypesForm.html', {'form': form, 'error': error})
    else:   
        form = VaccTypesForm()
    
        return render(request, 'home/vaccTypes/vaccTypesForm.html', {'form': form})
    
    
@login_required
@permission_required('web.change_vaccinationstype', raise_exception=True)
def VaccTypesEditView(request, vacctypeid):
    """
    Vistas para edicion de tipos de vacuna
    
    Args:
        request: Peticion.
        vacctypeid: Identificador del tipo de vacunacion.
        
    Returns:
        Render de home/vaccTypes/vaccTypesForm.html o  redireccionamiento a vaccTypesList.
    """
    error = ''
    
    vaccTypeRes = get_object_or_404(Vaccinationstype, id=vacctypeid)
    if request.method == "POST":
        form = VaccTypesForm(request.POST, instance = vaccTypeRes)
        try:
            if form.is_valid():
                form.save()
                logger.info(f"El tipo de vacuna '{form.cleaned_data['name']}' fue actualizada con exito")
                return redirect('vaccTypesList')
        except Exception as e:
            error = "Error al actualizar el tipo de vacuna"
            logger.error(f"Error al editar tipo de vacuna '{vacctypeid}': {e}")

        # Mostramos el error
        return render(request, 'home/vaccTypes/vaccTypesForm.html', {'form': form, 'error': error})
    else:   
        form = VaccTypesForm(instance = vaccTypeRes)
    
        return render(request, 'home/vaccTypes/vaccTypesForm.html', {'form': form})


@login_required
@permission_required('web.delete_vaccinationstype', raise_exception=True)
def VaccTypesDeleteView(request, vacctypeid):
    """
    Vista para eliminar un tipo de vacuna por su ID
    
    Args:
        request: Peticion.
        vacctypeid: Identificador del tipo de vacunacion.
        
    Returns:
        Redireccionamiento a vaccTypesList.
    """
    vaccTypeRes = get_object_or_404(Vaccinationstype, id=vacctypeid)
    if request.method == "POST":
        try:
            nombre = vaccTypeRes.name
            vaccTypeRes.delete()
            logger.info(f"El tipo de vacuna '{nombre}' fue eliminado con exito")
        except Exception as e:
            logger.error(f"Error al eliminar tipo de vacuna '{vacctypeid}': {e}")

    return redirect('vaccTypesList')
    
    
@login_required
@permission_required('web.view_treatmenttype', raise_exception=True)
def TreatTypesListView(request):
    """
    Vista para listar los tipos de tratamientos
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/treatTypes/treatTypesList.html.
    """
    limit = int(request.GET.get('limit', 10))
    page_number = int(request.GET.get('page', 1))
    filter_text = request.GET.get('filter', '').strip()

    treatTypes = Treatmenttype.objects.all().order_by('name')
    if filter_text:
        treatTypes = treatTypes.filter(Q(name__icontains=filter_text) | Q(dsc__icontains=filter_text))

    paginator = Paginator(treatTypes, limit)
    pageObj = paginator.get_page(page_number)

    return render(request, 'home/treatTypes/treatTypesList.html', {
        'list': pageObj,
        'limit': limit,
        'filter': filter_text,
    })


@login_required
@permission_required('web.add_treatmenttype', raise_exception=True)
def TreatTypesCreateView(request):
    """
    Vista para crear tipos de tratamientos
    
    Args:
        request: Peticion.
        
    Returns:
        Render de home/treatTypes/treatTypesForm.html o redireccionamiento a treatTypesList.  
    """
    error = ''
        
    if request.method == "POST":
        form = TreatTypesForm(request.POST)
        print(form.is_valid())
        print(form.cleaned_data)
        if form.is_valid():
            form.save()
            logger.info(f"El tipo de tratamiento '{form.cleaned_data['name']}' fue creado con exito")
            return redirect('treatTypesList')

        # Mostramos el error
        return render(request, 'home/treatTypes/treatTypesForm.html', {'form': form, 'error': error})
    else:   
        form = TreatTypesForm()
    
        return render(request, 'home/treatTypes/treatTypesForm.html', {'form': form})
    
    
@login_required
@permission_required('web.change_treatmenttype', raise_exception=True)
def TreatTypesEditView(request, treattypeid):
    """
    Vista para editar los tipos de tratamientos
    
    Args:
        request: Peticion.
        treattypeid: Identificador del tipo de tratamiento.
        
    Returns:
        Render de home/treatTypes/treatTypesForm.html.
    """
    error = ''
    
    treatTypeRes = get_object_or_404(Treatmenttype, id=treattypeid)
    if request.method == "POST":
        form = TreatTypesForm(request.POST, instance = treatTypeRes)
        print(form.is_valid())
        print(form.cleaned_data)
        if form.is_valid():
            form.save()
            logger.info(f"El tipo de tratamiento '{form.cleaned_data['name']}' fue actualizado con exito")
            return redirect('treatTypesList')

        # Mostramos el error
        return render(request, 'home/treatTypes/treatTypesForm.html', {'form': form, 'error': error})
    else:   
        form = TreatTypesForm(instance = treatTypeRes)
    
        return render(request, 'home/treatTypes/treatTypesForm.html', {'form': form})


@login_required
@permission_required('web.delete_treatmenttype', raise_exception=True)
def TreatTypesDeleteView(request, treattypeid):
    """
    Vista para eliminar un tipo de tratamiento por su ID
    
    Args:
        request: Peticion.
        treattypeid: Identificador del tipo de tratamiento.
        
    Returns:
        Redireccionamiento hacia el listado de tipos de tratamientos.
    """
    treatTypeRes = get_object_or_404(Treatmenttype, id=treattypeid)
    if request.method == "POST":
        try:
            nombre = treatTypeRes.name
            treatTypeRes.delete()
            logger.info(f"El tipo de tratamiento '{nombre}' fue eliminado con exito")
        except Exception as e:
            logger.error(f"Error al eliminar tipo de tratamiento '{treattypeid}': {e}")

    return redirect('treatTypesList')
    

def LogoutView(request):
    """
    Vista para hacer el cierre de sesion del usuario
    
    Args:
        request: Peticion
        
    Returns:
        Redireccionamiento hacia el login   
    """
    logout(request)
    return redirect('login')


@login_required
@permission_required('auth.view_user', raise_exception=True)
def ProfileListView(request):
    """
    Vista para listar los diferentes usuarios que se encuentra registrados y tienen profile
    
    Args:
        request: Peticion
        
    Returns:
        Render de home/users/userList.html
    """
    limit = int(request.GET.get('limit', 10))
    page_number = int(request.GET.get('page', 1))
    filter_text = request.GET.get('filter', '').strip()

    users = (
        Profile.objects.select_related('userid')
        .annotate(
            pets_count=Count('userid__pet', distinct=True),
            app_count=Count('userid__appointment', distinct=True),
        )
        .order_by('name')
    )
    if filter_text:
        users = users.filter(
            Q(name__icontains=filter_text) |
            Q(lastname__icontains=filter_text) |
            Q(contactemail__icontains=filter_text)
        )

    paginator = Paginator(users, limit)
    pageObj = paginator.get_page(page_number)

    return render(request, 'home/users/userList.html', {
        'list': pageObj,
        'limit': limit,
        'filter': filter_text,
    })

@login_required
@permission_required('auth.add_user', raise_exception=True)
def ProfileCreateFormView(request):  
    """
    Vista para crear usuarios nuevos
    
    Args:
        request: Peticion
        
    Returns:
        Render de home/users/userForm.html
    """    
    error = ''

    if request.method == "POST":
        form = ProfileForm(request.POST)
        try:
            if form.is_valid():
                email = form.cleaned_data['email']
                username = form.cleaned_data['username']
                password = form.cleaned_data['password']
                group = form.cleaned_data['group']

                # Validamos si ya existe un usuario con ese username o correo
                userFinded = User.objects.filter(username=username)
                if len(userFinded) > 0:
                    error = f"El username '{username}' ya se encuentra registrado"
                    raise RegistroDuplicadoError(error)

                emailFinded = User.objects.filter(email=email)
                if len(emailFinded) > 0:
                    error = f"El correo '{email}' ya se encuentra registrado"
                    raise RegistroDuplicadoError(error)

                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    first_name=form.cleaned_data['name'],
                    last_name=form.cleaned_data['lastname'],
                )

                if group.name.lower() == 'administrador':
                    user.is_staff = True
                    user.save()

                user.groups.add(group)

                profile = form.save(commit=False)
                profile.userid = user
                profile.contactemail = email
                if 'archivo' in request.FILES:
                    archivo_subido = request.FILES['archivo']
                    bytes_archivo = archivo_subido.read()
                    profile.profilepicture = base64.b64encode(bytes_archivo).decode('utf-8')
                    profile.mimetype = archivo_subido.content_type
                profile.save()

                logger.info(f"El usuario '{email}' fue creado con exito")
                return redirect('usersList')
        except RegistroDuplicadoError as e:
            logger.warning(str(e))
        except Exception as e:
            error = "Error al crear el usuario"
            logger.error(f"Error al crear usuario: {e}")

        # Mostramos el error
        return render(request, 'home/users/userForm.html', {'form': form, 'error': error})
    else:   
        form = ProfileForm()
    
        return render(request, 'home/users/userForm.html', {'form': form})
    

@login_required
@permission_required('auth.change_user', raise_exception=True)
def ProfileEditFormView(request, profileid):    
    """
    Vista para editar usuarios existentes
    
    Args:
        request: Peticion
        profileid: Identificador del perfil que se desea editar
        
    Returns:
        Render de home/users/userForm.html
    """
    error = ''

    profileRes = get_object_or_404(Profile, id=profileid)
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profileRes)
        try:
            if form.is_valid():
                email = form.cleaned_data['email']
                username = form.cleaned_data['username']
                password = form.cleaned_data['password']
                group = form.cleaned_data['group']
                user = profileRes.userid

                userFinded = User.objects.filter(username=username).exclude(id=user.id)
                if len(userFinded) > 0:
                    error = f"El username '{username}' ya se encuentra registrado"
                    raise RegistroDuplicadoError(error)

                emailFinded = User.objects.filter(email=email).exclude(id=user.id)
                if len(emailFinded) > 0:
                    error = f"El correo '{email}' ya se encuentra registrado"
                    raise RegistroDuplicadoError(error)

                profile = form.save(commit=False)
                profile.contactemail = email
                profile.save()

                user.username = username
                user.email = email
                user.first_name = form.cleaned_data['name']
                user.last_name = form.cleaned_data['lastname']
                if password:
                    user.set_password(password)
                user.is_staff = group.name.lower() == 'administrador'
                user.save()

                user.groups.set([group])

                logger.info(f"El usuario '{email}' fue editado con exito")
                return redirect('usersList')
        except RegistroDuplicadoError as e:
            logger.warning(str(e))
        except Exception as e:
            error = "Error al editar el usuario"
            logger.error(f"Error al editar usuario '{profileid}': {e}")

        # Mostramos el error
        return render(request, 'home/users/userForm.html', {'form': form, 'error': error})
    else:   
        form = ProfileForm(
            instance=profileRes,
            initial={
                'email': profileRes.contactemail,
                'username': profileRes.userid.username,
                'group': profileRes.userid.groups.first(),
            }
        )
    
        return render(request, 'home/users/userForm.html', {'form': form})


@login_required
@permission_required('auth.delete_user', raise_exception=True)
def ProfileDeleteView(request, profileid):
    """
    Vista para eliminar un usuario por su ID de perfil (solo si no tiene mascotas ni citas)
    
    Args:
        request: Peticion
        profileid: Identificador del perfil que se desea eliminar
        
    Returns:
        Redireccionamiento hacia usersList
    """
    profileRes = get_object_or_404(Profile, id=profileid)
    if request.method == "POST" and profileRes.userid != request.user:
        try:
            pets = Pet.objects.filter(ownerid=profileRes.userid)
            apps = Appointment.objects.filter(veterinarianid=profileRes.userid)
            if len(pets) == 0 and len(apps) == 0:
                email = profileRes.contactemail or profileRes.userid.username
                profileRes.userid.delete()
                logger.info(f"El usuario '{email}' fue eliminado con exito")
        except Exception as e:
            logger.error(f"Error al eliminar usuario '{profileid}': {e}")

    return redirect('usersList')


# Vistas de error personalizadas
def Error403View(request, exception=None):
    """
    Vista personalizada para error 403 (Sin permisos)
    
    Args:
        request: Peticion
        exception: Excepcion por la cual se levanta esta vista
        
    Returns:
        Render de 403.html
    """
    return render(request, '403.html', status=403)


def Error404View(request, exception=None):
    """
    Vista personalizada para error 404 (Pagina no encontrada)
    
    Args:
        request: Peticion
        exception: Excepcion por la cual se levanta esta vista
        
    Returns:
        Render de 404.html
    """
    return render(request, '404.html', status=404)