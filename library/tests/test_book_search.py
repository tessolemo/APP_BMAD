"""Tests pour la fonctionnalité de recherche de livres (Story 3.1)."""

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from library.models import Book


class BookSearchTests(TestCase):
    """Tests pour la recherche dans la vue book_list (Story 3.1)."""

    def setUp(self):
        """Préparation : utilisateur, et plusieurs livres pour tester la recherche."""
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.client.login(username="testuser", password="testpass123")
        self.url = reverse("library:book_list")

        # Création du catalogue de test
        self.book1 = Book.objects.create(
            title="Le Seigneur des Anneaux",
            author="J.R.R. Tolkien",
            genre="Fantasy",
            publication_year=1954,
            description="L'anneau unique pour les gouverner tous.",
        )
        self.book2 = Book.objects.create(
            title="Fondation",
            author="Isaac Asimov",
            genre="Science-Fiction",
            publication_year=1951,
            description="Le déclin de l'empire galactique et le plan de Hari Seldon.",
        )
        self.book3 = Book.objects.create(
            title="L'Étranger",
            author="Albert Camus",
            genre="Roman",
            publication_year=1942,
            description="Aujourd'hui, maman est morte. Ou peut-être hier, je ne sais pas.",
        )

    def test_search_by_title_substring_t1(self):
        """Test (T1) : recherche par sous-chaîne du titre."""
        response = self.client.get(self.url, {"q": "seigneur"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.book1, response.context["books"])
        self.assertNotIn(self.book2, response.context["books"])
        self.assertNotIn(self.book3, response.context["books"])

    def test_search_by_author_substring_t2(self):
        """Test (T2) : recherche par portion du nom de l'auteur."""
        response = self.client.get(self.url, {"q": "Asimov"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.book2, response.context["books"])
        self.assertNotIn(self.book1, response.context["books"])
        self.assertNotIn(self.book3, response.context["books"])

    def test_search_by_genre(self):
        """Test : recherche par genre (FR8)."""
        response = self.client.get(self.url, {"q": "Roman"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.book3, response.context["books"])
        self.assertNotIn(self.book1, response.context["books"])

    def test_search_by_year(self):
        """Test : recherche par année de publication (FR8)."""
        response = self.client.get(self.url, {"q": "1954"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.book1, response.context["books"])
        self.assertNotIn(self.book2, response.context["books"])

    def test_search_by_description(self):
        """Test : recherche par contenu de la description (FR8)."""
        response = self.client.get(self.url, {"q": "empire galactique"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.book2, response.context["books"])
        self.assertNotIn(self.book3, response.context["books"])

    def test_search_no_results_t3(self):
        """Test (T3) : recherche sans résultat affiche un message adapté."""
        response = self.client.get(self.url, {"q": "Harry Potter"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["books"]), 0)
        # Vérifie que le message "Aucun livre trouvé" est présent
        self.assertContains(response, "Aucun livre ne correspond à votre recherche")
        self.assertContains(response, "Harry Potter")

    def test_search_empty_query_returns_all(self):
        """Test : recherche avec requête vide renvoie tout le catalogue."""
        response = self.client.get(self.url, {"q": ""})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["books"]), 3)
        self.assertIn(self.book1, response.context["books"])
        self.assertIn(self.book2, response.context["books"])
        self.assertIn(self.book3, response.context["books"])

    def test_search_requires_login(self):
        """Test : la vue de recherche nécessite l'authentification."""
        self.client.logout()
        response = self.client.get(self.url, {"q": "test"})
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("library:login"), response.url)
