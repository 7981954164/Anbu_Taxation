from django.contrib.auth import get_user_model
from django.db import models

# Create your models here.
from django.db import models


class TaxRecord(models.Model):
    name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()

    def __str__(self):
        return f"{self.name} - {self.amount}"


User = get_user_model()


def tax_upload_path(instance, filename):
    # stores uploads in media/uploads/<user_id>/<YYYY-MM-DD>/<filename>
    from datetime import date
    d = date.today().isoformat()
    return f'uploads/user_{instance.user.id}/{d}/{filename}'


class TaxDocument(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='tax_documents')
    title = models.CharField(max_length=200, blank=True)
    file = models.FileField(upload_to=tax_upload_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.title or self.file.name}"
