from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import RegisterForm

def register(response):
    if response.method == "POST":
        form = RegisterForm(response.POST)
        if form.is_valid():
            form.save() #saves new user in the user database

        return redirect("/dashboard")
    else:
        form = RegisterForm()
    form = RegisterForm
    return render(response, "register/register.html", {"form" : form})

