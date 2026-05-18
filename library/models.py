"""Modèles métier pour l'application Library."""
import datetime
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Book(models.Model):
    """Modèle représentant un Livre dans la bibliothèque.
    
    Champs:
    - title: Titre du livre
    - author: Auteur du livre
    - genre: Genre littéraire
    - publication_year: Année de publication
    - description: Description ou résumé du livre
    """

    title = models.CharField(
        max_length=255,
        verbose_name="Titre",
        help_text="Titre du livre"
    )
    author = models.CharField(
        max_length=255,
        verbose_name="Auteur",
        help_text="Nom de l'auteur"
    )
    genre = models.CharField(
        max_length=100,
        verbose_name="Genre",
        help_text="Genre littéraire du livre"
    )
    publication_year = models.IntegerField(
        verbose_name="Année de publication",
        validators=[
            MinValueValidator(1000),
            MaxValueValidator(datetime.datetime.now().year + 10)
        ],
        help_text="Année de publication (entre 1000 et l'année courante + 10 ans)"
    )
    description = models.TextField(
        verbose_name="Description",
        blank=True,
        default="",
        help_text="Description ou résumé du livre"
    )

    class Meta:
        verbose_name = "Livre"
        verbose_name_plural = "Livres"
        ordering = ["-id"]

    def __str__(self):
        """Retourner le titre du livre comme représentation textuelle."""
        return self.title

