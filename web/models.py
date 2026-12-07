from django.db import models
from django.contrib.auth.models import User
from django.contrib.postgres.fields import ArrayField
import uuid
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils import timezone

# Create your models here.
class Profiles(models.Model):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(max_length=254)
    lastname = models.CharField(max_length=254)
    profilepicture = models.TextField(null = True)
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
    ('', 'N/A'),
    ('CREATED', 'Cita/vacuna/tratamiento Creado'),
    ('CANCELED', 'Cita cancelada'),
    ('SOON_DATE', 'Cita pronto'),
    ('VAC_SOON', 'Vacuna pronto'),
]

# Notificaciones
class Notifications(models.Model):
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
    ('M', 'Macho'),
    ('H', 'Hembra'),
    ('', 'N/A')
]

# Mascotas
class Pets(models.Model):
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
        max_length = 2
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
    
# Citas Medicas
class Appointments(models.Model):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    scheduled = models.DateTimeField()
    reason = models.CharField(max_length = 1000)
    notes = models.CharField(max_length = 3000)
    visitdate = models.DateTimeField()
    weight = models.DecimalField(
        max_digits = 5,
        decimal_places = 3,
        default = 0
    )
    symptoms = models.CharField(max_length = 500)
    diagnosis = models.CharField(max_length = 500)
    observations = models.CharField(max_length = 3000)
    
    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    # FK
    petid = models.ForeignKey(Pets, on_delete=models.CASCADE)
    veterinarianid = models.ForeignKey(User, on_delete=models.RESTRICT)
    
    def __str__(self):
        return f"{self.scheduled}"
    
    
# Recetas
class Recipes(models.Model):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    medicines = ArrayField(
        models.CharField(max_length = 254),
        blank = True
    )
    indications = ArrayField(
        models.CharField(max_length = 254),
        blank = True
    )
    frequency = models.CharField(max_length = 1000)

    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    # FK
    appointmentid = models.ForeignKey(Appointments, on_delete=models.RESTRICT)
    
    def __str__(self):
        return f"{self.id}"
    
    
# Tipos de Vacuna
class Vaccinationstypes(models.Model):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(max_length = 254)
    dsc = models.CharField(max_length = 1000)

    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    def __str__(self):
        return f"{self.name}"
    

# Vacunaciones
class Vaccinations(models.Model):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    serial = models.CharField(max_length = 254)
    aplieddate = models.DateField(
        validators = [
            MaxValueValidator(
                limit_value = timezone.localdate,
                message = "Fecha de aplicacion no puede ser mayor a hoy"
            )
        ]
    )
    nextdate = models.DateField(
        validators = [
            MinValueValidator(
                limit_value = timezone.localdate,
                message = "Fecha de proxima vacuna no puede ser menor a hoy"
            )
        ]
    )
    notes = models.CharField(max_length = 3000)
    
    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    # FK
    vactype = models.ForeignKey(Vaccinationstypes, on_delete=models.RESTRICT)
    appointmentid = models.ForeignKey(Appointments, on_delete=models.RESTRICT)
    
    def __str__(self):
        return f"{self.serial}"
    
# Tipos de tratamientos
class Treatmenttypes(models.Model):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(max_length = 254)
    dsc = models.CharField(max_length = 1000)

    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    def __str__(self):
        return f"{self.name}"
    
# Tratamientos
class Treatments(models.Model):
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    observations = models.CharField(max_length = 3000)
    
    createdat = models.DateTimeField(auto_now_add = True)
    updatedat = models.DateTimeField(auto_now = True)
    
    # FK
    treatid = models.ForeignKey(Treatmenttypes, on_delete=models.RESTRICT)
    appointmentid = models.ForeignKey(Appointments, on_delete=models.RESTRICT)
    
    def __str__(self):
        return f"{self.treatid.name}"