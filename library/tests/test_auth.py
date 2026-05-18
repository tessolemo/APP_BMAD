"""Tests d'authentification — story 1.3."""

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthTests(TestCase):
    """Tests des vues d'authentification (tests smoke sans rendu de templates)."""

    def setUp(self):
        """Configuration des tests."""
        self.user = User.objects.create_user(username="testuser", password="testpass123")

    def test_urls_resolvable(self):
        """Vérifie que les URLs d'auth sont résolubles."""
        self.assertEqual(reverse("library:login"), "/login/")
        self.assertEqual(reverse("library:logout"), "/logout/")
        self.assertEqual(reverse("library:home"), "/")

    def test_user_creation(self):
        """Vérifie la création d'utilisateur."""
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(self.user.username, "testuser")

    def test_user_authentication(self):
        """Vérifie l'authentification d'utilisateur."""
        from django.contrib.auth import authenticate
        user = authenticate(username="testuser", password="testpass123")
        self.assertIsNotNone(user)
        self.assertEqual(user.username, "testuser")

    def test_user_authentication_invalid(self):
        """Vérifie l'échec d'authentification avec mauvais mot de passe."""
        from django.contrib.auth import authenticate
        user = authenticate(username="testuser", password="wrongpass")
        self.assertIsNone(user)
