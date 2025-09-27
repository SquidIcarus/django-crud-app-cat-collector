from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

from django.http import HttpResponse


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def dresses(request):
    return render(request, 'dresses.html')


def cats(request):
    return render(request, 'cats.html')


def cakes(request):
    return render(request, 'cakes.html')


def cookies(request):
    return render(request, 'cookies.html')
