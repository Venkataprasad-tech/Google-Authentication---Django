from django.http import HttpResponse
from django.shortcuts import render
from .models import GeeksModel

def hello_geeks(request):
    return HttpResponse("Hello Geeks")

def list_view(request):
    context = {}
    context["dataset"] = GeeksModel.objects.all()
    return render(request, "list_view.html", context)
