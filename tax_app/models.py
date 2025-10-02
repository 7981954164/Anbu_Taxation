from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

def tax_upload_path(instance, filename):
    from datetime import date
    d = date.today().isoformat()
    return f'uploads/user_{instance.user.id}/{d}/{filename}'

class TaxDocument(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tax_documents')
    title = models.CharField(max_length=200, blank=True)
    file = models.FileField(upload_to=tax_upload_path)
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.title or self.file.name}"
