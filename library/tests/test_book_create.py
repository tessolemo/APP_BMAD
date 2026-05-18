"""Tests pour la vue book_create (Story 2.1 — Ajouter un nouveau livre)."""

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from library.models import Book


class BookCreateViewTests(TestCase):
    """Tests pour la vue book_create (FBV — Story 2.1)."""

    def setUp(self):
        """Préparation : utilisateur de test et URL cible."""
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.url = reverse("library:book_create")
        self.valid_data = {
            "title": "Le Petit Prince",
            "author": "Antoine de Saint-Exupéry",
            "genre": "Conte philosophique",
            "publication_year": 1943,
            "description": "Un classique de la littérature française.",
        }

    # ── Protection auth ────────────────────────────────────────────────────────

    def test_create_requires_login_get(self):
        """Test : GET sans authentification redirige vers login (AC #3)."""
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("library:login"), response.url)

    def test_create_requires_login_post(self):
        """Test : POST sans authentification redirige vers login (AC #3)."""
        response = self.client.post(self.url, self.valid_data)
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("library:login"), response.url)
        self.assertEqual(Book.objects.count(), 0)

    # ── GET — affichage du formulaire ──────────────────────────────────────────

    def test_create_get_authenticated_returns_200(self):
        """Test : GET authentifié retourne 200 (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_create_get_uses_correct_template(self):
        """Test : le bon template est utilisé (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertTemplateUsed(response, "library/book_form.html")
        self.assertTemplateUsed(response, "library/base.html")

    def test_create_get_context_contains_form(self):
        """Test : le contexte contient un formulaire vide (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertIn("form", response.context)

    def test_create_get_form_contains_csrf(self):
        """Test : le formulaire contient un token CSRF (AC #3)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertContains(response, "csrfmiddlewaretoken")

    # ── POST valide — création réussie ─────────────────────────────────────────

    def test_create_post_valid_creates_book(self):
        """Test : POST valide crée le livre en base de données (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        self.client.post(self.url, self.valid_data)
        self.assertEqual(Book.objects.count(), 1)

    def test_create_post_valid_persists_all_fields(self):
        """Test : tous les champs sont correctement persistés (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        self.client.post(self.url, self.valid_data)
        book = Book.objects.first()
        self.assertEqual(book.title, "Le Petit Prince")
        self.assertEqual(book.author, "Antoine de Saint-Exupéry")
        self.assertEqual(book.genre, "Conte philosophique")
        self.assertEqual(book.publication_year, 1943)
        self.assertEqual(book.description, "Un classique de la littérature française.")

    def test_create_post_valid_redirects_to_book_list(self):
        """Test : après création réussie, redirection vers book_list (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(self.url, self.valid_data)
        self.assertRedirects(response, reverse("library:book_list"))

    def test_create_post_valid_shows_success_message(self):
        """Test : un message de succès en français s'affiche (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(self.url, self.valid_data, follow=True)
        messages_list = list(response.context["messages"])
        self.assertTrue(
            any("succès" in str(m).lower() or "ajouté" in str(m).lower() for m in messages_list),
            "Le message de succès en français est absent."
        )

    def test_create_post_valid_without_description(self):
        """Test : création réussie sans description (champ optionnel) (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["description"] = ""
        response = self.client.post(self.url, data)
        self.assertEqual(Book.objects.count(), 1)
        self.assertRedirects(response, reverse("library:book_list"))

    # ── POST invalide — validation des erreurs ─────────────────────────────────

    def test_create_post_missing_title_shows_error(self):
        """Test : titre manquant → 200 + erreur sur le champ titre (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["title"] = ""
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 0)
        self.assertIn("form", response.context)
        self.assertTrue(response.context["form"].errors)

    def test_create_post_missing_author_shows_error(self):
        """Test : auteur manquant → 200 + pas de création (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["author"] = ""
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 0)

    def test_create_post_missing_genre_shows_error(self):
        """Test : genre manquant → 200 + pas de création (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["genre"] = ""
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 0)

    def test_create_post_invalid_year_too_low(self):
        """Test : année < 1000 → refus avec erreur (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["publication_year"] = 999
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 0)
        self.assertIn("publication_year", response.context["form"].errors)

    def test_create_post_invalid_year_too_high(self):
        """Test : année très élevée (99999) → refus avec erreur (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["publication_year"] = 99999
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 0)

    def test_create_post_invalid_year_non_numeric(self):
        """Test : année non numérique → refus avec erreur (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["publication_year"] = "abc"
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 0)

    def test_create_post_all_fields_missing(self):
        """Test : formulaire vide → 200 + erreurs multiples (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(self.url, {})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 0)
        form = response.context["form"]
        self.assertIn("title", form.errors)
        self.assertIn("author", form.errors)
        self.assertIn("genre", form.errors)
        self.assertIn("publication_year", form.errors)

    # ── Lien depuis la liste ───────────────────────────────────────────────────

    def test_book_list_contains_create_link(self):
        """Test : la liste des livres contient un lien vers book_create (AC #3)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        self.assertContains(response, reverse("library:book_create"))

    # ── Cas spéciaux ──────────────────────────────────────────────────────────

    def test_create_book_with_accents_in_title(self):
        """Test : titre avec accents français persisté correctement."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["title"] = "Côté Cour, Côté Jardin"
        self.client.post(self.url, data)
        book = Book.objects.first()
        self.assertEqual(book.title, "Côté Cour, Côté Jardin")

    def test_create_book_appears_in_list(self):
        """Test : après création, le livre apparaît dans la liste."""
        self.client.login(username="testuser", password="testpass123")
        self.client.post(self.url, self.valid_data)
        response = self.client.get(reverse("library:book_list"))
        self.assertContains(response, "Le Petit Prince")
        self.assertContains(response, "Antoine de Saint-Exupéry")
