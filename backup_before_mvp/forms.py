from .models import TaxDocument
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django import forms
# Make sure TaxRecord is the model name for your tax data
from .models import TaxRecord


class TaxRecordForm(forms.ModelForm):
    class Meta:
        model = TaxRecord
        # Include fields you want in the form
        fields = ['name', 'amount', 'date']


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
        # limit size to e.g. 10 MB
        max_mb = 10
        if f.size > max_mb * 1024 * 1024:
            raise forms.ValidationError(f"File too large (max {max_mb} MB).")
        # optional: restrict content types
        allowed = ['application/pdf', 'image/jpeg', 'image/png']
        content_type = getattr(f, 'content_type', None)
        if content_type and content_type not in allowed:
            raise forms.ValidationError(
                "Unsupported file type. Allowed: PDF, JPG, PNG.")
        return f
