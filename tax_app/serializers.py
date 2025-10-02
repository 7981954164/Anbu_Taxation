from rest_framework import serializers
from .models import TaxDocument


class TaxDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxDocument
        fields = ['id', 'title', 'file', 'description', 'uploaded_at']
        read_only_fields = ['id', 'uploaded_at']
