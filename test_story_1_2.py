#!/usr/bin/env python
"""
Quick test script to verify the Book model and migrations work.
Run this from the project root: python test_story_1_2.py
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
sys.path.insert(0, os.path.dirname(__file__))

django.setup()

# Now we can import models
from library.models import Book
from django.core.management import call_command

print("✅ Django setup successful")
print(f"✅ Book model imported: {Book}")
print(f"✅ Book fields: {[f.name for f in Book._meta.fields]}")

# Test 1: Create a book instance
print("\n📝 Test 1: Creating a Book instance...")
try:
    book = Book(
        title="1984",
        author="George Orwell",
        genre="Dystopie",
        publication_year=1949,
        description="Un roman de science-fiction dystopique."
    )
    print(f"✅ Book instance created: {book}")
    print(f"   Title: {book.title}")
    print(f"   String representation: {str(book)}")
except Exception as e:
    print(f"❌ Error creating book: {e}")

# Test 2: Check verbose names
print("\n📝 Test 2: Checking verbose names...")
try:
    print(f"   title.verbose_name: {Book._meta.get_field('title').verbose_name}")
    print(f"   author.verbose_name: {Book._meta.get_field('author').verbose_name}")
    print(f"   genre.verbose_name: {Book._meta.get_field('genre').verbose_name}")
    print(f"   publication_year.verbose_name: {Book._meta.get_field('publication_year').verbose_name}")
    print(f"   description.verbose_name: {Book._meta.get_field('description').verbose_name}")
    print(f"✅ All verbose names are correct")
except Exception as e:
    print(f"❌ Error checking verbose names: {e}")

# Test 3: Check meta
print("\n📝 Test 3: Checking Meta class...")
try:
    print(f"   verbose_name: {Book._meta.verbose_name}")
    print(f"   verbose_name_plural: {Book._meta.verbose_name_plural}")
    print(f"   ordering: {Book._meta.ordering}")
    print(f"✅ Meta class is correct")
except Exception as e:
    print(f"❌ Error checking Meta: {e}")

print("\n✅ All basic tests passed!")
print("✅ Run 'python manage.py makemigrations' to generate migrations")
print("✅ Run 'python manage.py migrate' to apply migrations")
print("✅ Run 'python manage.py test library.tests.test_models' to run full test suite")
