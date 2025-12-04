from django.shortcuts import render, redirect
from .forms import TaxRecordForm
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics

from .models import TaxRecord
from .serializers import TaxRecordSerializer

# API Views


class HelloView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        return Response(data={"message": f"Hello, {request.user}!"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tax_info(request):
    return Response({"message": f"Hello, {request.user.username}. This is protected tax info."})


class TaxRecordListCreate(generics.ListCreateAPIView):
    queryset = TaxRecord.objects.all()
    serializer_class = TaxRecordSerializer
    permission_classes = (IsAuthenticated,)

# Website Views


def index(request):
    return render(request, 'tax_app/index.html')


def about(request):
    return render(request, 'tax_app/about.html')


def contact(request):
    if request.method == "POST":
        print("Contact Form Submitted:", request.POST)
    return render(request, 'tax_app/contact.html')


def success(request):
    return render(request, 'tax_app/success.html')


def submit_tax(request):
    if request.method == 'POST':
        form = TaxRecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = TaxRecordForm()
    return render(request, 'tax_app/submit_tax.html', {'form': form})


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
