from rest_framework import generics, permissions
from .models import TaxDocument
from .serializers import TaxDocumentSerializer


class TaxDocumentCreateAPI(generics.CreateAPIView):
    queryset = TaxDocument.objects.all()
    serializer_class = TaxDocumentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
