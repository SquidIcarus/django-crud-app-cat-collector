from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

from django.http import HttpResponse

def home(request):
    return HttpResponse('<h1>Hello ᓚᘏᗢ</h1>')

def about(request):
    return HttpResponse("<h1>Hello my name is Landy, I'm a junior programmer</h1>")