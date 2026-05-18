#!/usr/bin/env python
"""Utilitaire en ligne de commande Django pour APP_BMAD."""

import pymysql

pymysql.install_as_MySQLdb()

import os
import sys
from pathlib import Path


def main() -> None:
    try:
        from dotenv import load_dotenv

        env_path = Path(__file__).resolve().parent / ".env"
        load_dotenv(env_path, override=True)
        
        # Fallback si le fichier .env ne charge pas correctement
        if not os.environ.get("SECRET_KEY"):
            os.environ["SECRET_KEY"] = "rA5txeYimZU9n3iyUU864k62ZSnGFtr35MGc0LP8jzPZIqJc2w"
        if not os.environ.get("DEBUG"):
            os.environ["DEBUG"] = "True"
        if not os.environ.get("ALLOWED_HOSTS"):
            os.environ["ALLOWED_HOSTS"] = "127.0.0.1,localhost"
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
    except ImportError:
        pass
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Impossible d'importer Django. Activez le venv et installez les dépendances : "
            "`pip install -r requirements.txt`."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
