
from django.urls import path

from django.contrib.auth.views import LoginView, LogoutView

from AccountApp.views import (
    home,
    detailSpeciality,
    listSpecialities,
    AddSpecialityView,
    ListPatientView,
    mesRDV,
 
    UpdateRDVView,
    DeleteRDVView
)

urlpatterns = [
    path('home/<str:username>/', home, name='homePage'),

    path(
        'specialities/',
        listSpecialities.as_view(),
        name='listSpecialities'
    ),

    path(
        'specialities/<int:id>/',
        detailSpeciality,
        name='detailSpeciality'
    ),

    path(
        'specialities/add/',
        AddSpecialityView.as_view(),
        name='addSpeciality'
    ),

    path(
        'patients/',
        ListPatientView.as_view(),
        name='listPatients'
    ),

    path(
        'patients/<int:id>/mesRDV/',
        mesRDV,
        name='mesRDV'
    ),
    path(
    'rdv/update/<int:pk>/',
    UpdateRDVView.as_view(),
    name='updateRDV'
),
path('rdv/<int:pk>/delete/',
     DeleteRDVView.as_view(),
     name='deleteRDV'),
path(
    'login/',
    LoginView.as_view(template_name='account/login.html'),
    name='login'
),

path(
    'logout/',
    LogoutView.as_view(),
    name='logout'
),   
]
