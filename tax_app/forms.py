from django import forms
# Make sure TaxRecord is the model name for your tax data
from .models import TaxRecord


class TaxRecordForm(forms.ModelForm):
    class Meta:
        model = TaxRecord
        # Include fields you want in the form
        fields = ['name', 'amount', 'date']
