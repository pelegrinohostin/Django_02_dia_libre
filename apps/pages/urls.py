# apps/pages/urls.py
from django.urls import path
from .views import index, starter

app_name = "pages"


urlpatterns = [
    path("", index, name="index"),
    path("starter/", starter, name="starter"),
]