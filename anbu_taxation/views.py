def index(request):
    return render(request, 'tax_app/index.html')


def submit_tax(request):
    if request.method == 'POST':
        form = TaxRecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = TaxRecordForm()
    return render(request, 'tax_app/submit_tax.html', {'form': form})


def about(request):
    return render(request, 'tax_app/about.html')


def contact(request):
    return render(request, 'tax_app/contact.html')


def success(request):
    return render(request, 'tax_app/success.html')
from rest_framework import viewsets, permissions
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
