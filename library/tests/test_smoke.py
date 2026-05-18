"""Tests sans accès base — vérifient la configuration minimale du projet."""

from django.test import SimpleTestCase


class ProjectSmokeTests(SimpleTestCase):
    """SimpleTestCase : pas de création de base de test."""

    def test_secret_key_non_vide(self):
        from django.conf import settings

        self.assertTrue(settings.SECRET_KEY)

    def test_library_dans_installed_apps(self):
        from django.conf import settings

        self.assertIn("library.apps.LibraryConfig", settings.INSTALLED_APPS)

    def test_moteur_mysql(self):
        from django.conf import settings

        self.assertEqual(
            settings.DATABASES["default"]["ENGINE"],
            "django.db.backends.mysql",
        )

    def test_charset_utf8mb4(self):
        from django.conf import settings

        self.assertEqual(
            settings.DATABASES["default"]["OPTIONS"].get("charset"),
            "utf8mb4",
        )
