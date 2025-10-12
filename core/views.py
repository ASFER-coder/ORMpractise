from django.shortcuts import render
from .models import Dokon, Mahsulot

# Create your views here.

def index(request):
    dokonlar = Dokon.objects.all()
    dokon_list = []
    
    for dokon in dokonlar:
        maxsulotlar = dokon.mahsulotlar.all()
        dokon_list.append(
            {
                "dokon": dokon,
                "maxsulotlar": maxsulotlar
            }
        )
    return render(request, 'core/index.html', {"dokon_list": dokon_list})