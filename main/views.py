from django.shortcuts import render
from .models import GameInfo

def index(request):
    infos = GameInfo.objects.all()
    return render(request, 'index.html', {'infos': infos})
