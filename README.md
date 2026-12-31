# AgroMascotaDesk (`admin-veterinaria-animal`)

**Autor:** Samuel Antonio Rojas Dugarte  
**Repositorio:** https://github.com/samuelDear/admin-veterinaria-animal  
**URL:** https://admin-veterinaria-animal.vercel.app

Sistema web en Django para la gestión de una clínica veterinaria: mascotas, propietarios, citas médicas, vacunas, tratamientos, recetas e historial clínico con control de roles y permisos (`Usuario`, `Veterinario`, `Administrador`).

## Requisitos

- Python
- PostgreSQL

## Instalacion

- Clonar el repositorio:
  `git clone https://github.com/samuelDear/admin-veterinaria-animal`

- Ingreser al repositorio clonado: `cd admin-veterinaria-animal`
- Crear entorno virtual:
  `python -m venv venv`

- Activar entorno virtual:
  `source venv/Scripts/activate`

- Instalar dependencias:
  `pip install -r requirements.txt`

- Configurar variables de entorno (`.env` basado en `.env.sample` con `DATABASE_URL`, `DEBUG` y `ENCRYPT_HASH`)

- Ejecutar migraciones (Primera vez):
  `python manage.py migrate`

- Crear superusuario:
  `python manage.py createsuperuser`

- Iniciar el servidor local:
  `python manage.py runserver`

## Uso básico

- **Landing page:** `http://127.0.0.1:8000/`
- **Inicio de sesión / Registro:** `/login/` y `/register/`
- **Panel principal:** `/home/` (mascotas, citas, vacunas, tratamientos, recetas y usuarios según permisos del grupo)
- **Panel de administración Django:** `/admin/`
