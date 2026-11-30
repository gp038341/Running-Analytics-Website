from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return render(request, "home.html")

    #return HttpResponse("Hello, world. You're at the dashboard.")
    #to use a template: return render(request, "home.html")
