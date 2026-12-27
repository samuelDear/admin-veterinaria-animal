from django.db import models
from django.contrib.auth.models import User
from django.contrib.postgres.fields import ArrayField
import uuid
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils import timezone

# Create your models here.
class Profile(models.Model):
    """
    Entidad de perfil, usada para guardar datos personales de los usuarios

    Columnas:
        id (UUID): Identificador de perfil del usuario.
        name (str): Nombre del usuario.
        lastname (str): Apellido del usuario.
        profilepicture (str): String en base64 de la foto del usuario.
        phone (str): Numero de telefono del usuario.
        contactemail (str): Correo de contacto del usuario
        address (str): Direccion del usuario
        userid (User): Usuario perteneciente del perfil 
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(
        verbose_name = "Nombre",
        max_length=254
    )
    lastname = models.CharField(
        verbose_name = "Apellido",
        max_length=254
    )
    profilepicture = models.TextField(
        verbose_name = "Foto de perfil (base64)",
        null = True,
        blank = True
    )
    mimetype = models.CharField(
        verbose_name = "Tipo de imagen",
        max_length = 100,
        blank = True,
        default = ''
    )
    phone = models.CharField(
        verbose_name = "Teléfono",
        max_length=64
    )
    contactemail = models.CharField(
        verbose_name = "Correo de contacto",
        max_length = 254
    )
    address = models.CharField(
        verbose_name = "Dirección",
        max_length = 500
    )
    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    # FK
    userid = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name = "Usuario"
    )
    
    class Meta:
        ordering = ["name"]
        verbose_name = "Perfil"
        verbose_name_plural = "Perfiles"
    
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
class Notification(models.Model):
    """
    Entidad para notificaciones de los usuarios
    
    Columnas:
        id (UUID): Identificador de la notificacion.
        dsc (str): Descripcion de la notificacion.
        type (str): Tipo de notificacion.
        metadata (json): Informacion adicional para mostrar la notificacion.
        userid (User): Usuario perteneciente de la notificacion. 
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    dsc = models.CharField(
        verbose_name = "Mensaje",
        max_length=500
    )
    type = models.CharField(
        verbose_name = "Tipo de notificacion",
        max_length=128,
        choices = NOTI_TYPE,
        default = ''
    )
    metadata = models.JSONField(
        verbose_name = "Metadatos",
        default = dict,
        null = True
    )
    
    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    # FK
    userid = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name = "Usuario"
    )
    
    class Meta:
        ordering = ["createdat"]
        verbose_name = "Notificación"
        verbose_name_plural = "Notificaciones"
    
    def __str__(self):
        return f"Notificaciones ({self.get_type_display()})"
    
# Genero de mascota
GENDER = [
    ('M', 'Macho'),
    ('H', 'Hembra'),
    ('', 'N/A')
]

# Mascotas
class Pet(models.Model):
    """
    Entidad con los datos de las mascotas y tabla central del proyecto, 
    permitiendo el guardado de imagenes en base64

    Columnas:
        id (UUID): Identificador de la mascota.
        name (str): Nombre de la mascota.
        color (str): Color del pelaje.
        gender (str): Género de la mascota (Macho/Hembra).
        birthdate (date): Fecha de nacimiento.
        microchip (str): Numero o serial del microchip de la mascota.
        sterilized (bool): Check para saber si esta o no esterilizada la mascota.
        species (str): Raza de la mascota.
        photo (str): String del base64 de la imagen.
        mimetype (str): String con el tipo de imagen de la columna 'photo'.
        notes (str): Campo de notas u observaciones sobre la mascota.
        ownerid (User): Usuario propietario de la mascota.
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(
        verbose_name = "Nombre",
        max_length = 254
    )
    color = models.CharField(
        verbose_name = "Color",
        max_length = 254
    )
    gender = models.CharField(
        verbose_name = "Género",
        choices = GENDER,
        default = '',
        max_length = 2
    )
    birthdate = models.DateField(
        verbose_name = "Fecha de nacimiento",
        validators = [
            MaxValueValidator(
                limit_value = timezone.localdate,
                message = "Fecha de nacimiento no puede ser mayor a hoy"
            )
        ]
    )
    microchip = models.CharField(
        verbose_name = "Microchip",
        max_length = 500
    )
    sterilized = models.BooleanField(
        verbose_name = "Esterilizado",
        default = False
    )
    species = models.CharField(
        verbose_name = "Raza",
        max_length = 254
    )
    photo = models.TextField(
        verbose_name = "Foto (base64)",
        null = True,
        blank = True
    )
    mimetype = models.CharField(
        verbose_name = "Tipo de imagen",
        max_length = 100,
        blank = True
    )
    notes = models.CharField(
        verbose_name = "Notas",
        max_length = 3000,
        null = True,
        blank = True
    )
    active = models.BooleanField(
        verbose_name = "Activo",
        default = True
    )
    
    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    # FK
    ownerid = models.ForeignKey(
        User,
        on_delete=models.RESTRICT,
        verbose_name = "Dueño"
    )
    
    class Meta:
        ordering = ["createdat"]
        verbose_name = "Mascota"
        verbose_name_plural = "Mascotas"
    
    def __str__(self):
        return f"{self.name} ({self.color})"
    
# Citas Medicas
class Appointment(models.Model):
    """
    Entidad para las citas de los animales y datos de la consulta

    Columnas:
        id (UUID): Identificador de la cita.
        scheduled (datetime): Fecha y hora de la cita.
        reason (str): Motivo de la cita.
        notes (str): Notas de la cita.
        visitdate (datetime): Hora de llegada a la cita.
        weight (decimal): Peso de la mascota en la cita.
        symptoms (str): Sintomas de la mascota si posee.
        diagnosis (str): Diagnostico de la mascota si posee.
        observations (str): Observaciones del veterinario en la cita.
        petid (Pet): Mascota que asiste a la cita.
        veterinarianid (User): Usuario veterinario que atiende la cita.
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    scheduled = models.DateTimeField(
        verbose_name = "Fecha de la cita"
    )
    reason = models.CharField(
        verbose_name = "Motivo",
        max_length = 1000
    )
    notes = models.CharField(
        verbose_name = "Notas", 
        max_length = 3000
    )
    visitdate = models.DateTimeField(
        verbose_name = "Fecha asistencia de cita",
        null = True,
        blank = True
    )
    
    weight = models.DecimalField(
        verbose_name = "Peso",
        max_digits = 5,
        decimal_places = 3,
        default = 0,
        null = True,
        blank = True
    )
    symptoms = models.CharField(
        verbose_name = "Síntomas",
        max_length = 500,
        null = True,
        blank = True
    )
    diagnosis = models.CharField(
        verbose_name = "Diagnosticos",
        max_length = 500,
        null = True,
        blank = True
    )
    observations = models.CharField(
        verbose_name = "Observaciones",
        max_length = 3000,
        null = True,
        blank = True
    )
    
    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    # FK
    petid = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        verbose_name = "Mascota"
    )
    veterinarianid = models.ForeignKey(
        User,
        on_delete=models.RESTRICT,
        verbose_name = "Veterinario responsable"
    )
    
    class Meta:
        ordering = ["createdat"]
        verbose_name = "Cita"
        verbose_name_plural = "Citas"
    
    def __str__(self):
        return f"{self.scheduled} {self.reason}"
    
    
# Recetas
class Recipe(models.Model):
    """
    Entidad para guardado de recetas medicas en caso de ser necesarios
    Esto va relacionado con las citas medicas

    Columnas:
        id (UUID): Identificador de la receta.
        medicines (str[]): Arreglo con los medicamentos de la receta.
        indications (str[]): Arreglo con las indicaciones de la receta.
        frequency (str): Frecuencia de consumo de medicamentos o acciones indicadas.
        appointmentid (Appointment): Cita medica a la cual pertenece la receta.
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    medicines = ArrayField(
        models.CharField(max_length = 254),
        verbose_name = "Medicamentos",
        blank = True
    )
    indications = ArrayField(
        models.CharField(max_length = 254),
        verbose_name = "Indicaciones",
        blank = True
    )
    frequency = models.CharField(
        max_length = 1000,
        verbose_name = "Frecuencia"
    )

    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    # FK
    appointmentid = models.ForeignKey(
        Appointment,
        on_delete=models.RESTRICT,
        verbose_name = "Cita médica"
    )
    
    class Meta:
        ordering = ["createdat"]
        verbose_name = "Receta"
        verbose_name_plural = "Recetas"
    
    def __str__(self):
        return f"{self.id}"
    
    
# Tipos de Vacuna
class Vaccinationstype(models.Model):
    """
    Entidad que alimenta el select de tipo de vacunacion
    Permitiendo crecer la lista en caso de ser necesario
    
    Columnas:
        id (UUID): Identificador del tipo de vacuna.
        name (str): Nombre del tipo de vacuna.
        dsc (str): Descripcion del tipo de vacuna.
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(
        verbose_name = "Nombre",
        max_length = 254
    )
    dsc = models.CharField(
        verbose_name = "Descripción",
        max_length = 1000,
        null = True,
        blank = True
    )

    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    class Meta:
        ordering = ["name"]
        verbose_name = "Tipo de vacuna"
        verbose_name_plural = "Tipos de vacunas"
    
    def __str__(self):
        return f"{self.name}"
    

# Vacunaciones
class Vaccination(models.Model):
    """
    Entidad para las vacunas de los animales
    Esto permite llevar un control de cuando se aplico
    el serial de la vacuna
    y cuando es la proxima vacunacion ya que algunas varian
    
    Columnas:
        id (UUID): Identificador del tipo de vacuna.
        serial (str): Serial de la vacuna.
        aplieddate (date): Fecha de la aplicacion de la vacuna.
        nextdate (date): Fecha de la proxima vacunacion.
        vactype (Vaccinationstype): Tipo de vacuna aplicada.
        appointmentid (Appointment): Cita en la que fue aplicada la vacunacion.
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    serial = models.CharField(
        verbose_name = "Serial",
        max_length = 254
    )
    aplieddate = models.DateField(
        verbose_name = "Fecha de aplicación",
        validators = [
            MaxValueValidator(
                limit_value = timezone.localdate,
                message = "Fecha de aplicacion no puede ser mayor a hoy"
            )
        ]
    )
    nextdate = models.DateField(
        verbose_name = "Proxima fecha de aplicación",
        validators = [
            MinValueValidator(
                limit_value = timezone.localdate,
                message = "Fecha de proxima vacuna no puede ser menor a hoy"
            )
        ]
    )
    notes = models.CharField(
        verbose_name = "Notas",
        max_length = 3000,
        null = True,
        blank = True
    )
    
    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    # FK
    vactype = models.ForeignKey(
        Vaccinationstype,
        on_delete=models.RESTRICT,
        verbose_name = "Tipo de vacunación",
    )
    appointmentid = models.ForeignKey(
        Appointment,
        on_delete=models.RESTRICT,
        verbose_name = "Cita médica"
    )
    
    class Meta:
        ordering = ["createdat"]
        verbose_name = "Vacuna"
        verbose_name_plural = "Vacunas"
    
    def __str__(self):
        return f"{self.serial}"
    
# Tipos de tratamientos
class Treatmenttype(models.Model):
    """
    Entidad para los tipos de tratamientos
    esto permite alimentar el select de los tipo de tratamiento al crear tratamientos
    permitiendo que pueda crecer con la aplicacion y aplicar servicios de la veterinaria
    
    Columnas:
        id (UUID): Identificador del tipo de tratamiento.
        name (str): Nombre del tipo de tratamiento (Ejemplos: Operaciones, desparasitaciones, peluqueria, chequeos).
        dsc (str): Descripcion detalle del tipo de tratamiento.
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    name = models.CharField(
        verbose_name = "Nombre",
        max_length = 254
    )
    dsc = models.CharField(
        verbose_name = "Descripción",
        max_length = 1000,
        null = True,
        blank = True
    )

    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    class Meta:
        ordering = ["createdat"]
        verbose_name = "Tipo de tratamiento"
        verbose_name_plural = "Tipos de tratamientos"
    
    def __str__(self):
        return f"{self.name}"
    
# Tratamientos
class Treatment(models.Model):
    """
    Entidad para guardado y control de tratamientos en animales
    Aca van las operaciones, desparasitaciones, peluqueria
    
    Columnas:
        id (UUID): Identificador de la notificacion.
        observations (str): Observaciones del tratamiento aplicado.
        treatid (Treatmenttype): Identificador del tipo de tratamiento aplicado
        appointmentid (Appointment): Identificador de la cita medica donde se realizo el tratamiento
    """
    id = models.UUIDField(
        primary_key = True,
        default = uuid.uuid4,
        editable = False
    )
    observations = models.CharField(
        verbose_name = "Descripción",
        max_length = 3000,
        null = True,
        blank = True
    )
    
    createdat = models.DateTimeField(
        verbose_name = "Fecha de creación",
        auto_now_add = True
    )
    updatedat = models.DateTimeField(
        verbose_name = "Fecha de actualización",
        auto_now = True
    )
    
    # FK
    treatid = models.ForeignKey(
        Treatmenttype,
        on_delete=models.RESTRICT,
        verbose_name = "Tratamiento",
    )
    appointmentid = models.ForeignKey(
        Appointment,
        on_delete=models.RESTRICT,
        verbose_name = "Cita médica"
    )
    
    class Meta:
        ordering = ["createdat"]
        verbose_name = "Tratamiento"
        verbose_name_plural = "Tratamientos"
    
    def __str__(self):
        return f"{self.treatid.name}"