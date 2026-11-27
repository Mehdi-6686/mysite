from django.shortcuts import render
from django.http import HttpResponse, JsonResponse


def index(request):
    return render(request, 'web/home.html')

def about_view(request):
    return render(request, 'web/about.html')

def contact_view(request):
    return render(request, 'web/contact.html')