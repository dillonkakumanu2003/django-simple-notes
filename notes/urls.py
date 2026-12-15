from django.urls import path
from .views import home, about, add_note

urlpatterns = [
    path("", home, name="home-page"),
    path("about/", about, name="about-page"),
    path("add/", add_note, name="add-note-page"),
]
