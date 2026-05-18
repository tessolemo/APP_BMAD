"""
Point d'entrée ASGI pour les serveurs asynchrones.
"""

import pymysql

pymysql.install_as_MySQLdb()

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_asgi_application()
