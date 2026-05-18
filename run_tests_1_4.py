#!/usr/bin/env python
"""Script de test pour Story 1.4 - Afficher le catalogue des livres."""

import os
import sys
import django
from pathlib import Path

# Setup Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
sys.path.insert(0, str(Path(__file__).parent))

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

# Now run the tests
from django.test.utils import get_runner
from django.conf import settings

TestRunner = get_runner(settings)
test_runner = TestRunner(verbosity=2, interactive=False, keepdb=True)

# Run tests for the views
failures = test_runner.run_tests(["library.tests.test_views"])
sys.exit(bool(failures))
