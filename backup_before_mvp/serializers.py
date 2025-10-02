from .models import TaxDocument
from rest_framework import serializers
from .models import TaxRecord


class TaxRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxRecord
        fields = '__all__'


class TaxDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxDocument
        fields = ['id', 'title', 'file', 'description', 'uploaded_at']
        read_only_fields = ['id', 'uploaded_at']
