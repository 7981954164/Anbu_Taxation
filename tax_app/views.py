from django.shortcuts import render, redirect
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics

from .models import TaxRecord
from .forms import TaxRecordForm
from .serializers import TaxRecordSerializer

# =====================
# API VIEWS
# =====================

class HelloView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        return Response({"message": f"Hello, {request.user}!"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tax_info(request):
    return Response({
        "message": f"Hello {request.user.username}, this is protected tax info."
    })


class TaxRecordListCreate(generics.ListCreateAPIView):
    queryset = TaxRecord.objects.all()
    serializer_class = TaxRecordSerializer
    permission_classes = (IsAuthenticated,)


# =====================
# WEBSITE VIEWS
# =====================

def index(request):
    return render(request, 'tax_app/index.html')


def about(request):
    return render(request, 'tax_app/about.html')


def contact(request):
    return render(request, 'tax_app/contact.html')


def submit_tax(request):
    if request.method == 'POST':
        form = TaxRecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = TaxRecordForm()
    return render(request, 'tax_app/submit_tax.html', {'form': form})


def success(request):
    return render(request, 'tax_app/success.html')
def index(request):
    return render(request, 'tax_app/index.html')
