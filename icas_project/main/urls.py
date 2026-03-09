from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('mission/', views.mission, name='mission'),
    path('objectives/', views.objectives, name='objectives'),
    path('notices/', views.notices, name='notices'),
    path('downloads/', views.downloads, name='downloads'),
    path('contact/', views.contact, name='contact'),
]