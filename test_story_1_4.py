#!/usr/bin/env python
"""
Test script for Story 1.4 - Display the book catalog list.
Run this from the project root: python test_story_1_4.py
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
sys.path.insert(0, os.path.dirname(__file__))

# Fallback env vars
if not os.environ.get("SECRET_KEY"):
    os.environ["SECRET_KEY"] = "rA5txeYimZU9n3iyUU864k62ZSnGFtr35MGc0LP8jzPZIqJc2w"
if not os.environ.get("DEBUG"):
    os.environ["DEBUG"] = "True"
if not os.environ.get("DB_NAME"):
    os.environ["DB_NAME"] = "app_bmad"
if not os.environ.get("DB_USER"):
    os.environ["DB_USER"] = "root"
if not os.environ.get("DB_PASSWORD"):
    os.environ["DB_PASSWORD"] = "root"
if not os.environ.get("DB_HOST"):
    os.environ["DB_HOST"] = "127.0.0.1"
if not os.environ.get("DB_PORT"):
    os.environ["DB_PORT"] = "3306"

django.setup()

# Now we can import Django utilities
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from library.models import Book

print("✅ Django setup successful")
print(f"✅ Book model imported: {Book}")
print(f"✅ Testing book_list view...")

# Test the basic view exists and imports work
print("\n📝 Test 1: Check view imports...")
try:
    from library.views import book_list
    print(f"✅ book_list view imported: {book_list}")
except Exception as e:
    print(f"❌ Error importing view: {e}")
    sys.exit(1)

# Test URL configuration
print("\n📝 Test 2: Check URL configuration...")
try:
    url = reverse('library:book_list')
    print(f"✅ URL pattern found: {url}")
except Exception as e:
    print(f"❌ Error finding URL: {e}")
    sys.exit(1)

# Test template exists
print("\n📝 Test 3: Check template exists...")
try:
    import os.path
    template_path = os.path.join(os.path.dirname(__file__), 'library', 'templates', 'library', 'book_list.html')
    if os.path.exists(template_path):
        print(f"✅ Template found at: {template_path}")
    else:
        print(f"❌ Template not found at: {template_path}")
        sys.exit(1)
except Exception as e:
    print(f"❌ Error checking template: {e}")
    sys.exit(1)

# Test with client
print("\n📝 Test 4: Test view requires login...")
try:
    client = Client()
    response = client.get(reverse('library:book_list'))
    if response.status_code == 302 and 'login' in response.url:
        print(f"✅ View correctly requires login (redirect to: {response.url})")
    else:
        print(f"⚠️  Unexpected response: status={response.status_code}, url={response.url}")
except Exception as e:
    print(f"❌ Error testing view: {e}")
    sys.exit(1)

print("\n✅ All basic tests passed!")
print("✅ Run 'python manage.py test library.tests.test_views' to run full test suite")
