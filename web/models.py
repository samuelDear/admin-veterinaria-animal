from django.db import models
from django.contrib.auth.models import User
import uuid
from django.core.validators import MaxValueValidator
from django.utils import timezone

# Create your models here.
class Profiles(models):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(max_length=254)
    lastname = models.CharField(max_length=254)
    profilepicture = models.textField(null = True)
    phone = models.CharField(max_length=64)
    contactemail = models.CharField(max_length = 254)
    address = models.CharField(max_length = 500)
    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    # FK
    userid = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.name} {self.lastname}"

# Tipos de notificaciones
NOTI_TYPE = [
    ('N/A', ''),
    ('Cita/vacuna/tratamiento Creado', 'CREATED'),
    ('Cita cancelada', 'CANCELED'),
    ('Cita pronto', 'SOON_DATE'),
    ('Vacuna pronto', 'VAC_SOON'),
]

# Notificaciones
class Notifications(models):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    dsc = models.CharField(max_length=500)
    type = models.CharField(
        max_length=128,
        choices = NOTI_TYPE,
        default = ''
    )
    metadata = models.JSONField(
        default = dict,
        null = True
    )
    
    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    # FK
    userid = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Notificaciones ({self.get_type_display()})"
    
# Genero de mascota
GENDER = [
    ('Macho', 'M'),
    ('Hembra', 'H'),
    ('N/A', '')
]

# Mascotas
class Pets(models):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(max_length = 254)
    color = models.CharField(max_length = 254)
    gender = models.CharField(
        choices = GENDER,
        default = '',
    )
    birthdate = models.DateField(
        validators = [
            MaxValueValidator(
                limit_value = timezone.localdate,
                message = "Fecha de nacimiento no puede ser mayor a hoy"
            )
        ]
    )
    microchip = models.CharField(max_length = 500)
    sterilized = models.BooleanField(default = False)
    species = models.CharField(max_length = 254)
    photo = models.TextField()
    notes = models.CharField(max_length = 3000)
    active = models.BooleanField(default = True)
    
    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    # FK
    ownerid = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.name} ({self.color})"