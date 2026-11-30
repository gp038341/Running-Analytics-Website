from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    #return HttpResponse("Hello, world. You're at the dashboard.")
    return render(request, "home.html")

    #to use a template: return render(request, "home.html")
