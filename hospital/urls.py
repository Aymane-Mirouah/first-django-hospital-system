from django.urls import path
from .views import *

urlpatterns = [
    path('patients/', list_patients, name='patients'),
    path('create/',create_patient, name='create_patient'),
    path('delete/<int:pk>', delete_patient, name='delete_patient'),
    path('update/<int:pk>', update_patient, name='update_patient'),
    path('', home),
    path('patients/', list_patients),
]
