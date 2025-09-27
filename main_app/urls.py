from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('dresses/', views.dresses, name='dresses'),
    path('cats/', views.cats, name='cats'),
    path('cakes/', views.cakes, name='cakes'),
    path('cookies/', views.cookies, name='cookies'),
]
