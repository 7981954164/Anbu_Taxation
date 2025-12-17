from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('submit-tax/', views.submit_tax, name='submit_tax'),
    path('success/', views.success, name='success'),
]
