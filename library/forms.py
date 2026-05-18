"""Formulaires métier pour l'application Library."""
from django import forms

from library.models import Book


class BookForm(forms.ModelForm):
    """Formulaire de création et modification d'un Livre.

    Utilisé pour les vues book_create et book_update (FBV).
    Les widgets Bootstrap 5 sont appliqués directement pour cohérence
    avec base.html (Bootstrap 5.3.0 via CDN).
    """

    class Meta:
        model = Book
        fields = ['title', 'author', 'genre', 'publication_year', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex. : Les Misérables',
            }),
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex. : Victor Hugo',
            }),
            'genre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex. : Roman historique',
            }),
            'publication_year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex. : 1862',
                'min': 1000,
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Résumé ou description du livre (optionnel)',
            }),
        }
        labels = {
            'title': 'Titre',
            'author': 'Auteur',
            'genre': 'Genre',
            'publication_year': 'Année de publication',
            'description': 'Description',
        }
        error_messages = {
            'title': {'required': 'Le titre est obligatoire.'},
            'author': {'required': "L'auteur est obligatoire."},
            'genre': {'required': 'Le genre est obligatoire.'},
            'publication_year': {
                'required': "L'année de publication est obligatoire.",
                'invalid': "Veuillez saisir une année valide (nombre entier).",
            },
        }
