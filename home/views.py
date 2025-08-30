from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Home page")

def about(request):
    return HttpResponse("about page")

def booking(request):
    return HttpResponse("Booking page")

def doctors(request):
    return HttpResponse("doctors page")

def contact(request):
    return HttpResponse("contact page")


