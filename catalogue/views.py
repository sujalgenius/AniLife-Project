from django.shortcuts import render
from .models import Manhwa

# Create your views here.
def home(request):
    return render(request, 'home.html')

def catalogue(request):
    manhwa_list = Manhwa.objects.all()

    return render(
        request,
        'catalogue.html',
        {'manhwa_list': manhwa_list}
    )