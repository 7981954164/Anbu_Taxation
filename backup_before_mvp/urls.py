# tax_app/urls.py
from tax_app import views as tax_views
from .api_views import TaxDocumentCreateAPI
from .views import dashboard, upload_tax_document, register_view, login_view, logout_view
from django.urls import path
from .views import HelloView, TaxRecordListCreate, tax_info
from . import views

urlpatterns = [
    # API endpoints (these will be available under /api/ because project urls include this file under 'api/')
    path('hello/', HelloView.as_view(), name='hello'),
    path('taxrecords/', TaxRecordListCreate.as_view(),
         name='taxrecord-list-create'),
    path('tax-info/', tax_info, name='tax_info'),

    # If you want form views under /api/ remove them from here; they are covered by project urls.
]

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    path('dashboard/', dashboard, name='dashboard'),
    path('upload/', upload_tax_document, name='upload'),
]
# add to urlpatterns:
path('api/upload/', TaxDocumentCreateAPI.as_view(), name='api_upload'),
