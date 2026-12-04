from django.urls import path

from . import views

urlpatterns = [
    path("", views.app_home, name="app_home"),
    path("notes/", views.note_list, name="note_list"),
]
