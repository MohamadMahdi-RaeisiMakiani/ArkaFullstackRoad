from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("<h1>Hello, world!</h1>")

def welcome(request):
    entered_username = request.GET.get("username")
    if entered_username == "Mehrzad":
        return HttpResponse(f"<h1>Hello, world! Welcome to this page {entered_username}</h1>")
    else:
        return HttpResponse(f"<h1>Access Denied, You are not an authorized User!</h1>")

def goodbye(request):
    entered_name = request.POST.get("nameof")
    return HttpResponse(f"<h1>THIS IS A POST REQUEST. Goodbye {entered_name}.</h1>")