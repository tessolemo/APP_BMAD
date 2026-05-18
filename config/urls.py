"""Routage racine — URLs métier `library` ajoutées dans les stories suivantes."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("library.urls")),
]
