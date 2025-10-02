from django.urls import path
from . import views
from .api_views import TaxDocumentCreateAPI

urlpatterns = [
    # Website pages
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('submit-tax/', views.upload_tax_document, name='submit_tax'),
    path('success/', views.success, name='success'),

    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard & upload
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload/', views.upload_tax_document, name='upload'),

    # API
    path('api/upload/', TaxDocumentCreateAPI.as_view(), name='api_upload'),
]
