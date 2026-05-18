"""Tests pour la vue book_delete (Story 2.3 — Supprimer un livre)."""

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from library.models import Book


class BookDeleteViewTests(TestCase):
    """Tests pour la vue book_delete (FBV — Story 2.3)."""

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
        self.url = reverse("library:book_delete", kwargs={"pk": self.book.pk})

    # ── Protection auth ────────────────────────────────────────────────────────

    def test_delete_requires_login_get(self):
        """Test : GET sans authentification redirige vers login (AC #4)."""
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("library:login"), response.url)

    def test_delete_requires_login_post(self):
        """Test : POST sans authentification redirige vers login (AC #4)."""
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("library:login"), response.url)
        
        # Vérifie que le livre n'a pas été supprimé
        self.assertEqual(Book.objects.count(), 1)

    # ── GET — affichage de la confirmation ─────────────────────────────────────

    def test_delete_get_returns_200(self):
        """Test : GET authentifié avec pk valide retourne 200 (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_delete_get_uses_correct_template(self):
        """Test : le bon template de confirmation est utilisé (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertTemplateUsed(response, "library/book_confirm_delete.html")

    def test_delete_get_context_contains_book(self):
        """Test : le contexte contient le livre à supprimer (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertEqual(response.context["book"], self.book)

    def test_delete_get_invalid_pk_returns_404(self):
        """Test : GET avec pk inexistant retourne 404 (AC #4)."""
        self.client.login(username="testuser", password="testpass123")
        invalid_url = reverse("library:book_delete", kwargs={"pk": 9999})
        response = self.client.get(invalid_url)
        self.assertEqual(response.status_code, 404)

    # ── POST — suppression effective ───────────────────────────────────────────

    def test_delete_post_deletes_book(self):
        """Test : POST authentifié supprime le livre (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        self.client.post(self.url)
        self.assertEqual(Book.objects.count(), 0)

    def test_delete_post_redirects(self):
        """Test : après suppression, redirection vers book_list (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(self.url)
        self.assertRedirects(response, reverse("library:book_list"))

    def test_delete_post_success_message(self):
        """Test : un message de succès en français s'affiche après suppression (AC #2)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(self.url, follow=True)
        messages_list = list(response.context["messages"])
        self.assertTrue(
            any("succès" in str(m).lower() or "supprimé" in str(m).lower() for m in messages_list),
            "Le message de succès en français est absent."
        )

    # ── Bouton dans la liste ───────────────────────────────────────────────────

    def test_book_list_has_delete_link(self):
        """Test : la liste des livres contient un lien vers book_delete (AC #1)."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("library:book_list"))
        
        # On vérifie la présence du lien de suppression pour le livre
        self.assertContains(response, self.url)
        self.assertContains(response, "Supprimer")
