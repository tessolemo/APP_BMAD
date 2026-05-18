"""Vues métier — stories 1.3+."""

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from library.forms import BookForm
from library.models import Book


def login_view(request):
    """Vue de connexion (FBV)."""
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Bienvenue, {username} !")
                return redirect("library:home")
            else:
                messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
    else:
        form = AuthenticationForm()

    return render(request, "library/login.html", {"form": form})


def logout_view(request):
    """Vue de déconnexion (FBV)."""
    logout(request)
    messages.success(request, "Vous avez été déconnecté avec succès.")
    return redirect("library:login")


def home(request):
    """Vue d'accueil (redirection post-login)."""
    if request.user.is_authenticated:
        return render(request, "library/home.html", {"user": request.user})
    else:
        return redirect("library:login")


@login_required
def book_list(request):
    """Affiche la liste des livres de l'utilisateur (Story 1.4) et gère la recherche (Story 3.1)."""
    query = request.GET.get("q", "").strip()
    books = Book.objects.all().order_by("-id")
    
    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(genre__icontains=query) |
            Q(publication_year__icontains=query) |
            Q(description__icontains=query)
        )
        
    return render(request, "library/book_list.html", {"books": books, "query": query})


@login_required
def book_create(request):
    """Affiche le formulaire de création d'un livre et traite la soumission (Story 2.1)."""
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre ajouté avec succès !")
            return redirect("library:book_list")
    else:
        form = BookForm()
    return render(request, "library/book_form.html", {"form": form})


@login_required
def book_update(request, pk):
    """Affiche le formulaire de modification d'un livre et traite la soumission (Story 2.2)."""
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre modifié avec succès !")
            return redirect("library:book_list")
    else:
        form = BookForm(instance=book)
    return render(request, "library/book_form.html", {"form": form, "book": book, "is_update": True})


@login_required
def book_delete(request, pk):
    """Affiche la confirmation de suppression et traite la suppression (Story 2.3)."""
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Livre supprimé avec succès.")
        return redirect("library:book_list")
    return render(request, "library/book_confirm_delete.html", {"book": book})
