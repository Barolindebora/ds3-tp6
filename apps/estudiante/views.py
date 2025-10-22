from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def vista_home(request):
    return HttpResponse("BienVenidos")