from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm, TaxDocumentForm
from .models import TaxDocument

# Public pages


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

# Auth


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'tax_app/register.html', {'form': form})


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

# Upload & dashboard


@login_required
def dashboard(request):
    docs = TaxDocument.objects.filter(
        user=request.user).order_by('-uploaded_at')
    return render(request, 'tax_app/dashboard.html', {'docs': docs})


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
