# apps/portfolio/views.py
from django.shortcuts import render


def portfolio_details(request):
    return render(request, 'portfolio/details.html')