# apps/pages/views.py
from django.shortcuts import render

def index(request):
    return render(request, "pages/index.html")

def starter(request):
    return render(request, "pages/starter.html")