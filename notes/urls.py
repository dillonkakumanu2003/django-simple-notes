from django.urls import path
from .views import home, about, add_note, delete_note, delete_all

urlpatterns = [
    path("", home, name="home-page"),
    path("about/", about, name="about-page"),
    path("add/", add_note, name="add-note-page"),
    path("delete-note/<int:pk>/", delete_note, name="delete-note"),
    path("delete-all-notes/", delete_all, name="delete-all-notes"),
]
