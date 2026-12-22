"""
URL configuration for veterinaria_core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from web import views

urlpatterns = [
    path('', views.landingView, name="landing"),
    path('admin/', admin.site.urls),
    path('login/', views.LoginAuthView, name="login"),
    path('forgot/', views.ForgotView, name="forgot"),
    path('change/', views.ChangePwdView, name="change"),
    path('register/', views.RegisterView, name="register"),
    
    path('home/', views.HomeView, name="home"),
    path('home/profile/', views.MyProfileView, name="myProfile"),
    path('logout/', views.LogoutView, name='logout'),
    
    # USERS
    path('home/users/', views.ProfileListView, name="usersList"),
    path('home/users/create/', views.ProfileCreateFormView, name="createUserForm"),
    path('home/users/edit/<str:profileid>/', views.ProfileEditFormView, name="editUserForm"),
    path('home/users/delete/<str:profileid>/', views.ProfileDeleteView, name="deleteUserForm"),
    
    # PETS
    path('home/pets/', views.PetsListView, name="petslist"),
    path('home/pets/create/', views.PetsFormView, name="createPets"),
    path('home/pets/edit/<str:petid>/', views.PetsFormEditView, name="editPets"),
    path('home/pets/detail/<str:petid>/', views.PetsDetailView, name="detailPet"),
    path('home/pets/<str:petid>/photo/', views.PetsPhotoView, name="petPhoto"),
    
    # RECIPES
    path('home/recipes/', views.RecipesListView, name="recipeList"),
    path('home/recipes/detail/<str:recipeid>/', views.RecipeDetailView, name="recipeDetail"),
    path('home/pets/<str:petid>/recipe/create/', views.RecipeCreateView, name="createPetRecipe"),
    
    # VACCINATIONS
    path('home/vaccinations/', views.VaccinationsListView, name="vaccList"),
    path('home/pets/<str:petid>/vaccination/create/', views.VaccCreateView, name="createPetVacc"),
    
    # VACCINATIONS TYPES
    path('home/typesvaccinations/', views.VaccTypesListView, name="vaccTypesList"),
    path('home/typesvaccinations/create/', views.VaccTypesCreateView, name="createVaccTypes"),
    path('home/typesvaccinations/edit/<str:vacctypeid>/', views.VaccTypesEditView, name="editVaccTypes"),
    path('home/typesvaccinations/delete/<str:vacctypeid>/', views.VaccTypesDeleteView, name="deleteVaccTypes"),
    
    # TREATMENTS
    path('home/treatments/', views.TreatmentListView, name="treatmentList"),
    path('home/pets/<str:petid>/treatment/create/', views.TreatCreateView, name="createPetTreat"),
    
    # TREATMENTS TYPES
    path('home/typestreats/', views.TreatTypesListView, name="treatTypesList"),
    path('home/typestreats/create/', views.TreatTypesCreateView, name="createTreatTypes"),
    path('home/typestreats/edit/<str:treattypeid>/', views.TreatTypesEditView, name="editTreatTypes"),
    path('home/typestreats/delete/<str:treattypeid>/', views.TreatTypesDeleteView, name="deleteTreatTypes"),
    
    # APPOINTMENTS
    path('home/appointments/', views.AppointmentListView, name="appointmentsList"),
    path('home/appointments/create/', views.AppointmentCreateView, name="appointmentsCreate"),
    path('home/appointments/edit/<str:appid>/', views.AppointmentEditView, name="appointmentsEdit"),
    path('home/appointments/attend/<str:appid>/', views.AppointmentAttendView, name="appointmentsAttend"),
    path('home/appointments/delete/<str:appid>/', views.AppointmentDeleteView, name="appointmentsDelete"),
]

handler403 = 'web.views.Error403View'
handler404 = 'web.views.Error404View'
