# apps/services/urls.py
from django.urls import path

from .views import services_details


app_name = 'services'


urlpatterns = [
    path('', services_details, name="details"),

]