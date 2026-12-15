from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Note
from .forms import NoteForm

# Create your views here.


def home(request):
    notes = Note.objects.order_by("-id")
    return render(request, "notes/home.html", {"notes": notes})


def about(request):
    return render(request, "notes/about.html")


def add_note(request):
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home-page")
    else:
        form = NoteForm()

    return render(request, "notes/add.html", {"form": form})
