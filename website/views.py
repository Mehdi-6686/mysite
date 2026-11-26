from django.shortcuts import render
from django.http import HttpResponse, JsonResponse


def index(request):
    return HttpResponse('<h1>Home Page</h1>')

def about_view(request):
    return HttpResponse('<h1>About Page</p1>')

def contact_view(request):
    return HttpResponse('<h1>contact Page</p1>')