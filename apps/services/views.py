# apps/services/views.py
from django.shortcuts import render

def services_details(request):
    return render(request, "services/details.html")