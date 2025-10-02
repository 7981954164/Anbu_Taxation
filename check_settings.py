import django, sys
from django.conf import settings
django.setup()
print("Django version:", django.get_version())
print("INSTALLED_APPS contains tax_app? ", 'tax_app' in settings.INSTALLED_APPS)
print("INSTALLED_APPS contains rest_framework? ", 'rest_framework' in settings.INSTALLED_APPS)
print("TEMPLATES DIRS:", settings.TEMPLATES[0].get('DIRS'))
print("MEDIA_ROOT:", getattr(settings, 'MEDIA_ROOT', None))
