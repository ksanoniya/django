from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def home(request):
    return HttpResponse("Hye This First Page Of Django")


def sh(request):
    return HttpResponse("hello kalash")


def html_page(request):
    return render(request, "home\index.html")
