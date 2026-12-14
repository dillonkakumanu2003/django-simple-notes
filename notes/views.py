from django.shortcuts import render
from django.http import HttpResponse
from .models import Note

# Create your views here.


def home(request):
    notes = Note.objects.order_by("-id")
    return render(request, "notes/home.html", {"notes": notes})


def about(request):
    return render(request, "notes/about.html")
