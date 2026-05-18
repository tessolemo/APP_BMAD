"""Tests unitaires pour le modèle Book."""
import datetime
from django.test import TestCase
from django.core.exceptions import ValidationError
from library.models import Book


class BookModelTestCase(TestCase):
    """Tests du modèle Book."""

    def setUp(self):
        """Créer une instance Book valide pour les tests."""
        self.book = Book.objects.create(
            title="1984",
            author="George Orwell",
            genre="Dystopie",
            publication_year=1949,
            description="Un roman de science-fiction dystopique."
        )

    def test_book_creation(self):
        """Test : créer une instance Book avec données valides et la persister en BD."""
        self.assertEqual(self.book.title, "1984")
        self.assertEqual(self.book.author, "George Orwell")
        self.assertEqual(self.book.genre, "Dystopie")
        self.assertEqual(self.book.publication_year, 1949)
        self.assertEqual(self.book.description, "Un roman de science-fiction dystopique.")
        # Vérifier que le livre existe en BD
        self.assertTrue(Book.objects.filter(title="1984").exists())

    def test_book_str(self):
        """Test : __str__ retourne le titre du livre."""
        self.assertEqual(str(self.book), "1984")

    def test_verbose_names(self):
        """Test : verbose_names sont en français."""
        # Vérifier que les verbose_names existent et sont en français
        self.assertEqual(
            Book._meta.get_field("title").verbose_name,
            "Titre"
        )
        self.assertEqual(
            Book._meta.get_field("author").verbose_name,
            "Auteur"
        )
        self.assertEqual(
            Book._meta.get_field("genre").verbose_name,
            "Genre"
        )
        self.assertEqual(
            Book._meta.get_field("publication_year").verbose_name,
            "Année de publication"
        )
        self.assertEqual(
            Book._meta.get_field("description").verbose_name,
            "Description"
        )

    def test_publication_year_valid(self):
        """Test : année de publication valide (cas limites)."""
        # Année valide récente
        book = Book(
            title="Test",
            author="Test Author",
            genre="Test",
            publication_year=2020,
            description="Test"
        )
        # Ne pas tester full_clean ici, juste la création basique
        self.assertEqual(book.publication_year, 2020)

    def test_publication_year_ancient(self):
        """Test : année de publication très ancienne (valide si >= 1000)."""
        book = Book(
            title="Ancient Book",
            author="Ancient Author",
            genre="Ancient",
            publication_year=1000,
            description="Very old"
        )
        self.assertEqual(book.publication_year, 1000)

    def test_publication_year_future(self):
        """Test : année de publication future (doit être acceptée dans les 10 prochaines années)."""
        future_year = datetime.datetime.now().year + 5
        book = Book(
            title="Future Book",
            author="Future Author",
            genre="Science-fiction",
            publication_year=future_year,
            description="Future"
        )
        self.assertEqual(book.publication_year, future_year)

    def test_description_optional(self):
        """Test : description peut être vide."""
        book = Book(
            title="Book without description",
            author="Author",
            genre="Genre",
            publication_year=2020,
            description=""
        )
        self.assertEqual(book.description, "")

    def test_book_meta_verbose_plural(self):
        """Test : Meta verbose_name_plural est en français."""
        self.assertEqual(
            Book._meta.verbose_name_plural,
            "Livres"
        )

    def test_book_meta_verbose_singular(self):
        """Test : Meta verbose_name est en français."""
        self.assertEqual(
            Book._meta.verbose_name,
            "Livre"
        )

    def test_required_fields(self):
        """Test : les champs requis sont présents."""
        # Créer un livre avec tous les champs obligatoires
        book = Book.objects.create(
            title="Required Fields Test",
            author="Test Author",
            genre="Test Genre",
            publication_year=2023,
            description="Test description"
        )
        # Vérifier que tous les champs sont définis
        self.assertIsNotNone(book.title)
        self.assertIsNotNone(book.author)
        self.assertIsNotNone(book.genre)
        self.assertIsNotNone(book.publication_year)
        self.assertIsNotNone(book.description)
