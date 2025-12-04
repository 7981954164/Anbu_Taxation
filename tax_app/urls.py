from .views import HelloView, TaxRecordListCreate, tax_info
from . import views
from django.urls import path, include
from django.contrib import admin
from .views import TaxRecordListCreate, tax_info, HelloView
from django.urls import path

urlpatterns = [
    path('hello/', HelloView.as_view(), name='hello'),
    path('', tax_info, name='tax_info'),
    path('taxrecords/', TaxRecordListCreate.as_view(),
         name='taxrecord-list-create'),
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('tax_app.urls')),
]

urlpatterns = [
    path('hello/', HelloView.as_view(), name='hello'),
    path('', tax_info, name='tax_info'),  # this will respond to /api/
    path('taxrecords/', TaxRecordListCreate.as_view(),
         name='taxrecord-list-create'),
]


urlpatterns = [
    path('submit-tax/', views.submit_tax, name='submit_tax'),
    path('success/', views.success, name='success'),
]

urlpatterns = [
    # API Views
    path('hello/', HelloView.as_view(), name='hello'),
    path('', tax_info, name='tax_info'),  # responds to /api/
    path('taxrecords/', TaxRecordListCreate.as_view(),
         name='taxrecord-list-create'),

    # Form Views
    path('submit-tax/', views.submit_tax, name='submit_tax'),
    path('success/', views.success, name='success'),
]

urlpatterns = [
    # Website pages
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('submit-tax/', views.submit_tax, name='submit_tax'),
    path('success/', views.success, name='success'),

    # API endpoints
    path('hello/', HelloView.as_view(), name='hello'),
    path('taxrecords/', TaxRecordListCreate.as_view(),
         name='taxrecord-list-create'),
    path('tax-info/', tax_info, name='tax_info'),
]
