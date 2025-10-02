# tax_app/views.py
from django.contrib.auth.forms import AuthenticationForm
from .models import TaxDocument
from .forms import RegisterForm, TaxDocumentForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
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


# Registration view


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # log user in
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'tax_app/register.html', {'form': form})


# Login view (simple)


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'tax_app/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')

# Dashboard (lists user uploads)


@login_required
def dashboard(request):
    docs = TaxDocument.objects.filter(
        user=request.user).order_by('-uploaded_at')
    return render(request, 'tax_app/dashboard.html', {'docs': docs})

# Upload view


@login_required
def upload_tax_document(request):
    if request.method == 'POST':
        form = TaxDocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.user = request.user
            doc.save()
            return redirect('dashboard')
    else:
        form = TaxDocumentForm()
    return render(request, 'tax_app/upload.html', {'form': form})
