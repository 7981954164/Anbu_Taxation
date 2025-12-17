from django import forms
from .models import TaxRecord

class TaxRecordForm(forms.ModelForm):
    class Meta:
        model = TaxRecord
        fields = ['name', 'amount', 'date']
