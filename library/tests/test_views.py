"""Tests pour les vues métier (Stories 1.3+, spécialement Story 1.4)."""

from django.contrib.auth.models import User
from django.test import TestCase, Client
from django.urls import reverse

from library.models import Book


class BookListViewTests(TestCase):
    """Tests pour la vue book_list (Story 1.4)."""

    def setUp(self):
        """Préparation des données de test."""
        self.client = Client()
        # Créer un utilisateur de test
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        # Créer quelques livres de test
        self.book1 = Book.objects.create(
            title="Les Misérables",
            author="Victor Hugo",
            genre="Roman historique",
            publication_year=1862,
            description="Une épopée historique sur la France du XIXe siècle."
        )
        self.book2 = Book.objects.create(
            title="1984",
            author="George Orwell",
            genre="Dystopie",
            publication_year=1949,
            description="Un roman dystopique sur un régime totalitaire."
        )

    def test_book_list_requires_login(self):
        """Test : accès sans authentification redirige vers login."""
        response = self.client.get(reverse("library:book_list"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("library:login"), response.url)

    def test_book_list_authenticated_access(self):
        """Test : utilisateur authentifié accède à la page avec succès."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "library/book_list.html")

    def test_book_list_context_contains_books(self):
        """Test : le contexte contient la liste des livres."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        self.assertIn("books", response.context)
        books = response.context["books"]
        self.assertEqual(len(books), 2)

    def test_book_list_displays_all_books(self):
        """Test : tous les livres créés sont affichés."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        self.assertContains(response, "Les Misérables")
        self.assertContains(response, "Victor Hugo")
        self.assertContains(response, "1984")
        self.assertContains(response, "George Orwell")

    def test_book_list_displays_all_required_fields(self):
        """Test : tous les 5 champs requis sont affichés."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        # Vérifie la présence des champs pour le premier livre
        self.assertContains(response, self.book1.title)
        self.assertContains(response, self.book1.author)
        self.assertContains(response, self.book1.genre)
        self.assertContains(response, str(self.book1.publication_year))
        self.assertContains(response, self.book1.description)

    def test_book_list_empty(self):
        """Test : affichage correct quand la liste est vide."""
        # Supprimer tous les livres
        Book.objects.all().delete()
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        self.assertEqual(response.status_code, 200)
        # Vérifier que le message de liste vide s'affiche
        self.assertContains(response, "Aucun livre enregistré")
        # Vérifier que les livres ne sont pas listés
        self.assertNotContains(response, "Les Misérables")

    def test_book_list_with_special_characters(self):
        """Test : affichage correct de livres avec caractères spéciaux."""
        book3 = Book.objects.create(
            title="Côté Cour, Côté Jardin",
            author="Louis Ballard",
            genre="Comédie",
            publication_year=1956,
            description="Une pièce de théâtre hilarante avec des accents français."
        )
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        self.assertContains(response, "Côté Cour, Côté Jardin")
        self.assertContains(response, "Louis Ballard")

    def test_book_list_with_long_description(self):
        """Test : affichage correct de descriptions longues."""
        long_description = "A" * 500  # Description très longue
        book4 = Book.objects.create(
            title="Très Long Titre",
            author="Auteur Anonyme",
            genre="Littérature",
            publication_year=2020,
            description=long_description
        )
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        self.assertEqual(response.status_code, 200)
        # La description longue est tronquée (truncatewords) dans le template
        # On vérifie juste que la page s'affiche sans erreur

    def test_book_list_uses_correct_template(self):
        """Test : le template correct est utilisé."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        self.assertTemplateUsed(response, "library/book_list.html")
        self.assertTemplateUsed(response, "library/base.html")
