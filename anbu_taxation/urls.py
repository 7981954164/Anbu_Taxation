from tax_app import views
from django.contrib import admin
from django.urls import path, include
from tax_app import views  # Import views from your main app
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),

    # JWT authentication endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Your app's API URLs (REST endpoints)
    path('api/', include('tax_app.urls')),

    # Website pages
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('submit-tax/', views.submit_tax, name='submit_tax'),
    path('success/', views.success, name='success'),
]

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # API endpoints
    path('api/', include('tax_app.urls')),

    # Website pages
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('submit-tax/', views.submit_tax, name='submit_tax'),
    path('success/', views.success, name='success'),
]
# urls.py (project)
from django.urls import path, include
from rest_framework import routers

router = routers.DefaultRouter()
# from myapp.views import ItemViewSet
# router.register(r'items', ItemViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/auth/', include('rest_framework.urls')),  # optional browsable login
    # path('', include('myapp.urls')),  # existing includes
]
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns += [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
