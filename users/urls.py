"""Defines URL patterns for users"""
from django.urls import path, include
from . import views

app_name = 'users'
urlpatterns = [
    #Include default Auth Urls 
    path('', include('django.contrib.auth.urls')),
    #Registrattion page
    path('register/', views.register, name='register'),
]