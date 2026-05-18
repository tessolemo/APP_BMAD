"""Tests pour la vue book_update (Story 2.2 — Modifier un livre existant)."""

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from library.models import Book


class BookUpdateViewTests(TestCase):
    """Tests pour la vue book_update (FBV — Story 2.2)."""

    def setUp(self):
        """Préparation : utilisateur de test, livre de test et URL cible."""
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.book = Book.objects.create(
            title="Le Petit Prince",
            author="Antoine de Saint-Exupéry",
            genre="Conte philosophique",
            publication_year=1943,
            description="Un classique de la littérature française.",
        )
        
        # Un autre livre pour tester l'isolation
        self.other_book = Book.objects.create(
            title="1984",
            author="George Orwell",
            genre="Dystopie",
            publication_year=1949,
            description="Big Brother is watching you.",
        )
        
        self.url = reverse("library:book_update", kwargs={"pk": self.book.pk})
        self.valid_data = {
            "title": "Le Petit Prince (édition révisée)",
            "author": "Antoine de Saint-Exupéry",
            "genre": "Conte",
            "publication_year": 1943,
            "description": "Description mise à jour.",
        }

    # ── Protection auth ────────────────────────────────────────────────────────

    def test_update_requires_login_get(self):
        """Test : GET sans authentification redirige vers login (AC #4)."""
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("library:login"), response.url)

    def test_update_requires_login_post(self):
        """Test : POST sans authentification redirige vers login (AC #4)."""
        response = self.client.post(self.url, self.valid_data)
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("library:login"), response.url)
        
        # Vérifie que le livre n'a pas été modifié
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, "Le Petit Prince")

    # ── GET — affichage du formulaire ──────────────────────────────────────────

    def test_update_get_returns_200(self):
        """Test : GET authentifié avec pk valide retourne 200."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_update_get_uses_correct_template(self):
        """Test : le bon template est utilisé."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertTemplateUsed(response, "library/book_form.html")

    def test_update_get_prepopulates_form(self):
        """Test : le formulaire est pré-rempli avec les données du livre (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        form = response.context["form"]
        
        # Les données initiales du formulaire doivent correspondre au livre
        self.assertEqual(form.initial["title"], "Le Petit Prince")
        self.assertEqual(form.initial["author"], "Antoine de Saint-Exupéry")
        self.assertEqual(form.initial["genre"], "Conte philosophique")
        self.assertEqual(form.initial["publication_year"], 1943)
        self.assertEqual(form.initial["description"], "Un classique de la littérature française.")
        
        # Vérifie la présence de is_update dans le contexte
        self.assertTrue(response.context["is_update"])

    def test_update_get_invalid_pk_returns_404(self):
        """Test : GET avec pk inexistant retourne 404."""
        self.client.login(username="testuser", password="testpass123")
        invalid_url = reverse("library:book_update", kwargs={"pk": 9999})
        response = self.client.get(invalid_url)
        self.assertEqual(response.status_code, 404)

    # ── POST valide — modification réussie ─────────────────────────────────────

    def test_update_post_valid_modifies_book(self):
        """Test : POST valide modifie le livre en base de données (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        self.client.post(self.url, self.valid_data)
        
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, "Le Petit Prince (édition révisée)")
        self.assertEqual(self.book.genre, "Conte")
        self.assertEqual(self.book.description, "Description mise à jour.")

    def test_update_post_valid_redirects(self):
        """Test : après modification réussie, redirection vers book_list (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(self.url, self.valid_data)
        self.assertRedirects(response, reverse("library:book_list"))

    def test_update_post_valid_success_message(self):
        """Test : un message de succès en français s'affiche (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(self.url, self.valid_data, follow=True)
        messages_list = list(response.context["messages"])
        self.assertTrue(
            any("succès" in str(m).lower() or "modifié" in str(m).lower() for m in messages_list),
            "Le message de succès en français est absent."
        )

    def test_update_does_not_affect_other_books(self):
        """Test : la modification d'un livre n'affecte pas les autres."""
        self.client.login(username="testuser", password="testpass123")
        self.client.post(self.url, self.valid_data)
        
        # L'autre livre ne doit pas avoir changé
        self.other_book.refresh_from_db()
        self.assertEqual(self.other_book.title, "1984")
        self.assertEqual(self.other_book.author, "George Orwell")

    # ── POST invalide — validation des erreurs ─────────────────────────────────

    def test_update_post_missing_title(self):
        """Test : titre manquant → 200 + erreur + non modifié (AC #3)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["title"] = ""
        response = self.client.post(self.url, data)
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertIn("title", response.context["form"].errors)
        
        # Le livre en base ne doit pas avoir été modifié
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, "Le Petit Prince")

    def test_update_post_invalid_year(self):
        """Test : année invalide → 200 + erreur + non modifié (AC #3)."""
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["publication_year"] = 999  # Invalide (min=1000)
        response = self.client.post(self.url, data)
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertIn("publication_year", response.context["form"].errors)
        
        # Le livre en base ne doit pas avoir été modifié
        self.book.refresh_from_db()
        self.assertEqual(self.book.publication_year, 1943)

    # ── Lien depuis la liste ───────────────────────────────────────────────────

    def test_book_list_has_update_link(self):
        """Test : la liste des livres contient un lien vers book_update (AC #4)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        
        # On vérifie la présence du lien de mise à jour pour le livre
        self.assertContains(response, self.url)
        self.assertContains(response, "Modifier")
