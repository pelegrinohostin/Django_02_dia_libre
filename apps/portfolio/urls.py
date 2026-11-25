# apps/portfolio/urls.py
from django.urls import path
from .views import portfolio_details

app_name = 'portfolio'


urlpatterns = [
    path('', portfolio_details, name="details"),
    
    ]