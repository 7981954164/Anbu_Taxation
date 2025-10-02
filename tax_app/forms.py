from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import TaxDocument

User = get_user_model()


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")


class TaxDocumentForm(forms.ModelForm):
    class Meta:
        model = TaxDocument
        fields = ['title', 'file', 'description']

    def clean_file(self):
        f = self.cleaned_data.get('file')
        if not f:
            raise forms.ValidationError("No file uploaded.")
        max_mb = 10
        if f.size > max_mb * 1024 * 1024:
            raise forms.ValidationError(f"File too large (max {max_mb} MB).")
        allowed = ['application/pdf', 'image/jpeg', 'image/png']
        content_type = getattr(f, 'content_type', None)
        if content_type and content_type not in allowed:
            raise forms.ValidationError(
                "Unsupported file type. Allowed: PDF, JPG, PNG.")
        return f
